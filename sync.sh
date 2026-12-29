#!/usr/bin/env bash
# Sincroniza la configuración de Claude Code de este servidor con el repo claude-config.
#   sync.sh                   enseña qué cambiaría (solo hace git pull en el repo)
#   sync.sh --si ["mensaje"] --huella <h>  aplica los cambios, hace commit y push, solo si lo que
#                             subiría sigue siendo lo que enseñó el modo prueba (su «Huella: <h>»)
#   sync.sh --trozos          lista los cambios sin subir, uno a uno y con su hash
#   sync.sh --si "mensaje" --trozos a,b [--commits c]  sube solo esos, aunque otra sesión tenga cambios
#                             a medias (scripts/z4_trozos.py). Es la forma normal de subir lo de una sesión.
#   sync.sh --pendientes "mensaje" --trozos a,b  igual, pero solo acepta trozos de un .claude/pendientes.md
#                             de proyecto (sin --commits): se suben sin enseñárselos a Carlos (Carlos, 18-dic-2026)
#   --acepto-borrados         (con --si) deja que la fusión quite líneas del global de este servidor
# Barreras (Carlos, 9-dic-2026; una prueba quitó una regla del global): nunca borra líneas del
# global sin --acepto-borrados, copia cada fichero antes de escribirlo (~/.claude/z4-sync-copias,
# las 20 últimas) y, con el HOME real, solo se ejecuta desde ~/claude-config.
# global/ es común a todos los servidores: se fusiona a 3 bandas (git merge-file) con
# la versión de la última sincronización, guardada en .git/z4-base/.
# <servidor>/ solo lo escribe este servidor: se copia de aquí al repo, salvo si falta
# aquí (servidor reinstalado), que se restaura desde el repo.
# Solo toca lo que respalda (global/ y <servidor>/<proyecto>/{CLAUDE.md,memory,claude}):
# el código a medias de otras sesiones (p. ej. <servidor>/telegram/) ni lo bloquea ni se mezcla.
# Cada sesión hace commit de su código; el push sube todos los commits.
# Huella (Carlos, 15-dic-2026: dos --si subieron cambios de otras sesiones que no había visto): el modo
# prueba resume en una huella todo lo que subiría (repo frente al remoto, commits sin subir incluidos) y
# lo que cambiaría en el servidor; --si exige esa huella y, si no coincide, no toca nada.
set -euo pipefail

SI=0
MENSAJE=""
BORRADOS=0
HUELLA=""
TROZOS=0
ELEGIDOS=""
COMMITS=""
PEND=0
HORA_OK=()
while [ $# -gt 0 ]; do
  case "$1" in
    --si) [ "$PEND" = 0 ] || { echo "--si y --pendientes no van juntos." >&2; exit 2; }
          SI=1; if [ $# -gt 1 ] && [[ $2 != --* ]]; then MENSAJE=$2; shift; fi ;;
    --pendientes) [ "$SI" = 0 ] || { echo "--si y --pendientes no van juntos." >&2; exit 2; }
          SI=1; PEND=1; if [ $# -gt 1 ] && [[ $2 != --* ]]; then MENSAJE=$2; shift; fi ;;
    --acepto-borrados) BORRADOS=1 ;;
    --hora-futura-ok) HORA_OK=(--hora-futura-ok) ;;
    --huella) HUELLA=${2:-}; shift ;;
    --trozos) TROZOS=1; if [ $# -gt 1 ] && [[ $2 != --* ]]; then ELEGIDOS=$2; shift; fi ;;
    --commits) TROZOS=1; COMMITS=${2:-}; shift ;;
    *) echo "Uso: $0 [--si [\"mensaje del commit\"] --huella <h> | --trozos a,b] [--acepto-borrados]" >&2; exit 2 ;;
  esac
  shift
done

R=$(cd "$(dirname "$0")" && pwd)
# Barrera 3: con el HOME real, solo desde el repo de verdad (una copia de prueba escribiría
# en el ~/.claude real). Para probar el script, con HOME falso.
HOME_REAL=$(getent passwd "$(id -un)" | cut -d: -f6)
if [ "$(cd "$HOME" && pwd -P)" = "$(cd "$HOME_REAL" && pwd -P)" ] && \
   [ "$(cd "$R" && pwd -P)" != "$(cd "$HOME_REAL/claude-config" 2>/dev/null && pwd -P)" ]; then
  echo "sync.sh: con el HOME real solo se ejecuta desde $HOME_REAL/claude-config (este es $R). Para probarlo, con HOME falso." >&2
  exit 1
fi
cd "$R"
# Pendientes sin puntero en el índice de prioridades (Carlos, 20-dic-2026): solo avisa, en todos los modos.
python3 -I scripts/z4_prioridades.py || true
[ "$PEND" = 0 ] || [ "$TROZOS" = 1 ] || { echo "--pendientes va con --trozos a,b." >&2; exit 2; }
if [ "$TROZOS" = 1 ]; then
  [ -z "$HUELLA" ] || { echo "--trozos y --huella no van juntos." >&2; exit 2; }
  if [ "$SI" = 0 ]; then
    [ -z "$ELEGIDOS$COMMITS" ] || { echo "Para subirlos falta --si \"mensaje\"." >&2; exit 2; }
    exec python3 -I scripts/z4_trozos.py
  fi
  [ -n "$MENSAJE" ] || { echo "Falta el mensaje: $0 --si \"tipo: mensaje\" --trozos a,b" >&2; exit 2; }
  if [ "$PEND" = 1 ]; then
    exec python3 -I scripts/z4_trozos.py --solo-pendientes "${HORA_OK[@]}" --si "$MENSAJE" --trozos "$ELEGIDOS" --commits "$COMMITS"
  fi
  exec python3 -I scripts/z4_trozos.py --si "$MENSAJE" --trozos "$ELEGIDOS" --commits "$COMMITS"
fi
if [ "$SI" = 1 ]; then
  [ -n "$HUELLA" ] || { echo "Falta --huella <h>: ejecuta antes $0 sin --si, enséñale el cambio a Carlos y usa la huella que imprime." >&2; exit 2; }
  prueba=("$0"); [ "$BORRADOS" = 1 ] && prueba+=(--acepto-borrados)
  actual=$("${prueba[@]}" 2>/dev/null | sed -n 's/^Huella: //p' | tail -n 1) || true
  if [ "$actual" != "$HUELLA" ]; then
    echo "ALTO: lo que subiría ha cambiado desde el modo prueba (huella ${actual:-desconocida}, no $HUELLA)." >&2
    echo "Otra sesión ha tocado algo. No se ha tocado nada. Para subir solo lo tuyo: $0 --trozos, enséñale a Carlos tus trozos y pide su OK." >&2
    exit 1
  fi
fi
COPIAS=~/.claude/z4-sync-copias
S=$(cat .servidor 2>/dev/null) || { echo "Falta $R/.servidor (nombre clave del servidor)" >&2; exit 1; }
[ -f "$S/proyectos.txt" ] || { echo "Falta $R/$S/proyectos.txt" >&2; exit 1; }
# Proyectos: los de proyectos.txt y, con una línea «* <base>», los que aparecen solos (scripts/z4_proyectos.py; Carlos, 20-dic-2026).
PROY=$(python3 -I scripts/z4_proyectos.py "$R") || { echo "Falla scripts/z4_proyectos.py" >&2; exit 1; }
MENSAJE=${MENSAJE:-"chore($S): actualiza configuración de Claude Code"}
BASE=.git/z4-base
TMP=$(mktemp -d)
# Si algo falla o se corta a mitad, el repo vuelve a como estaba: nada a medio preparar. (29-dic-2026: una ejecución
# del 18-dic dejó 9 ficheros preparados y, desde entonces, sync.sh se paraba siempre y nadie lo vio.)
EN_MARCHA=0
deshaz_repo() {
  git reset -q -- "${P[@]}"
  local enhead; mapfile -t enhead < <(git ls-tree -r --name-only HEAD -- "${P[@]}")
  [ "${#enhead[@]}" = 0 ] || git checkout -q HEAD -- "${enhead[@]}"
  git clean -fdq -- "${P[@]}"
}
al_salir() {
  local e=$?
  trap - EXIT
  if [ "$EN_MARCHA" = 1 ]; then
    deshaz_repo || true
    echo "ERROR: sync.sh se ha cortado a mitad (salida $e). El repo está como antes; no se ha subido nada." >&2 || true
  fi
  rm -rf "$TMP"
  exit "$e"
}
trap al_salir EXIT

# Rutas que respalda este script; nada fuera de ellas se añade, se deshace ni se comprueba.
P=(global/CLAUDE.md global/settings.json)
for x in skills output-styles; do if [ -d "global/$x" ]; then P+=("global/$x"); fi; done   # git falla con una ruta que no existe
while read -r carpeta _; do
  case "$carpeta" in ''|'#'*) continue ;; esac
  P+=("$S/$carpeta/CLAUDE.md" "$S/$carpeta/memory" "$S/$carpeta/claude")
done <<< "$PROY"
# Turno con z4_trozos.py (al_dia), que mueve la rama al subir: a la vez, uno falla a mitad. Se suelta al salir.
exec 9> .git/z4-al-dia.lock
flock -w 120 9 || { echo "Otra subida lleva más de 2 minutos en marcha; no se ha tocado nada. Repite la orden." >&2; exit 1; }
if [ -n "$(git status --porcelain -- "${P[@]}")" ]; then
  echo "Hay cambios sin commit en lo que respalda sync.sh (no debería); revísalos antes:" >&2
  git status --short -- "${P[@]}" >&2
  exit 1
fi
otros=$(git status --porcelain)
if [ -n "$otros" ]; then
  echo "== Cambios sin commit de otras sesiones (no se tocan ni se suben):"
  printf '%s\n' "$otros"
fi
# Como «git pull --rebase --autostash», pero sin FETCH_HEAD, que otra subida a la vez puede pisar.
trae() {
  local i
  for i in 1 2 3; do git fetch -q && break; [ "$i" = 3 ] && return 1; sleep 1; done
  git rebase -q --autostash '@{u}'
}
trae
EN_MARCHA=1

CAMBIOS_LOCALES=0
# Deja en $1 (archivo del servidor) el contenido de $2. En modo prueba solo enseña el diff.
a_local() {
  if cmp -s "$1" "$2"; then return 0; fi
  CAMBIOS_LOCALES=1
  echo "== Cambia en el servidor: $1"
  # Etiquetas fijas: sin ellas, la cabecera lleva la ruta temporal y la hora, y la huella cambia en cada ejecución.
  diff -uN --label "$1" --label "$1 (repo)" "$1" "$2" | tee -a "$TMP/locales" || true
  if [ "$SI" = 1 ]; then
    mkdir -p "$(dirname "$1")"
    # Barrera 2: copia con fecha antes de escribir; se guardan las 20 últimas de cada fichero.
    if [ -f "$1" ]; then
      local n; n=$(basename "$1")
      # Skills: todas se llaman SKILL.md; la copia lleva la ruta para no mezclarlas.
      case "$1" in "$HOME"/.claude/skills/*) n=skill_$(printf '%s' "${1#"$HOME"/.claude/skills/}" | tr / _) ;; esac
      mkdir -p "$COPIAS"
      cp -p "$1" "$COPIAS/$n.$(date +%Y%m%d-%H%M%S)"
      find "$COPIAS" -maxdepth 1 -name "$n.*" -printf '%f\n' | sort -r | tail -n +21 | sed "s|^|$COPIAS/|" | xargs -r rm -f
    fi
    cp "$2" "$1"
  fi
}

# global/: CLAUDE.md, settings.json, los estilos de salida (~/.claude/output-styles/z4-*) y las skills personales z4-* (~/.claude/skills/z4-*/, todos sus
# ficheros; las demás, como synced/ de claude.ai, no se tocan). Una skill nueva aquí sube al repo y
# una del repo que falta aquí se instala: para borrar una skill, bórrala aquí y en global/skills/.
mapfile -t G < <({ printf '%s\n' CLAUDE.md settings.json
  for b in ~/.claude global; do
    if [ -d "$b/skills" ]; then (cd "$b" && find skills -path 'skills/z4-*' -type f); fi
    if [ -d "$b/output-styles" ]; then (cd "$b" && find output-styles -path 'output-styles/z4-*' -type f); fi
  done; } | sort -u)
for f in "${G[@]}"; do
  l=~/.claude/$f
  r=global/$f
  m=$TMP/global/$f
  mkdir -p "$(dirname "$m")" "$(dirname "$r")"
  if [ ! -f "$r" ]; then
    cp "$l" "$m"   # nuevo en este servidor (solo pasa con skills)
  elif [ ! -f "$l" ] || cmp -s "$l" "$r"; then
    cp "$r" "$m"
  elif [ -f "$BASE/$f" ]; then
    if ! git merge-file -p -L servidor -L base -L repo "$l" "$BASE/$f" "$r" > "$m"; then
      echo "Conflicto en $f: lo han cambiado este servidor y otro a la vez. Diff repo → servidor:" >&2
      diff -u "$r" "$l" >&2 || true
      exit 1
    fi
  else
    echo "$f es distinto aquí y en el repo, y no hay sincronización anterior con la que fusionar." >&2
    echo "Diff repo → servidor:" >&2
    diff -u "$r" "$l" >&2 || true
    echo "Decide qué versión vale y copia una encima de la otra antes de seguir." >&2
    exit 1
  fi
  # Barrera 1: la fusión nunca quita (ni cambia) líneas del global de este servidor sin permiso expreso.
  if [ -f "$l" ] && ! cmp -s "$l" "$m"; then
    quita=$(diff "$l" "$m" | grep -c '^<' || true)
    if [ "$quita" -gt 0 ] && [ "$BORRADOS" = 0 ]; then
      echo "ALTO: la fusión quitaría o cambiaría $quita línea(s) de $l. Líneas que se perderían:" >&2
      diff "$l" "$m" | grep '^<' >&2 || true
      echo "No se ha tocado nada. Si es a propósito: $0 --si [\"mensaje\"] --acepto-borrados" >&2
      exit 1
    fi
  fi
  a_local "$l" "$m"
  cp "$m" "$r"
done
# Si la primera skill acaba de llegar al repo, global/skills entra ahora en lo respaldado.
for x in skills output-styles; do
  if [ -d "global/$x" ] && [[ " ${P[*]} " != *" global/$x "* ]]; then P+=("global/$x"); fi
done

while read -r carpeta ruta; do
  case "$carpeta" in ''|'#'*) continue ;; esac
  d=$S/$carpeta
  mem=~/.claude/projects/$(printf '%s' "$ruta" | sed 's/[^a-zA-Z0-9]/-/g')/memory
  mkdir -p "$d/memory"
  if [ -f "$ruta/CLAUDE.md" ]; then
    cp -p "$ruta/CLAUDE.md" "$d/CLAUDE.md"
  elif [ -f "$d/CLAUDE.md" ]; then
    a_local "$ruta/CLAUDE.md" "$d/CLAUDE.md"
  fi
  if [ -n "$(ls -A "$mem" 2>/dev/null)" ]; then
    rsync -a --delete "$mem/" "$d/memory/"
  elif [ -n "$(ls -A "$d/memory")" ]; then
    CAMBIOS_LOCALES=1
    echo "== Se restaura la memoria en $mem"
    if [ "$SI" = 1 ]; then
      mkdir -p "$mem"
      rsync -a "$d/memory/" "$mem/"
    fi
  fi
  # Ficheros .md de la carpeta .claude del proyecto (hechos.md, pendientes.md…): se leen bajo demanda.
  cl=$ruta/.claude
  mkdir -p "$d/claude"
  if compgen -G "$cl/*.md" > /dev/null; then
    rsync -a --delete --include='*.md' --exclude='*' "$cl/" "$d/claude/"
  elif [ -n "$(ls -A "$d/claude")" ]; then
    CAMBIOS_LOCALES=1
    echo "== Se restauran los .md de $cl"
    if [ "$SI" = 1 ]; then
      mkdir -p "$cl"
      rsync -a "$d/claude/" "$cl/"
    fi
  fi
done <<< "$PROY"

# Un proyecto puede no tener CLAUDE.md (las fichas): git add falla con una ruta que no existe ni aquí ni en el repo.
existe=()
for x in "${P[@]}"; do
  if [ -e "$x" ] || [ -n "$(git ls-tree --name-only HEAD -- "$x")" ]; then existe+=("$x"); fi
done
P=("${existe[@]}")
git add -A -- "${P[@]}"
if git diff --cached --quiet; then
  echo "== Repo: sin cambios"
else
  echo "== Cambios en el repo:"
  git diff --cached --stat
  git diff --cached
  # Fechas futuras en lo añadido (CLAUDE.md global, sección I): solo avisa, hay plazos que lo son.
  futuras=$(git diff --cached -U0 | grep '^+[^+]' | python3 -I "$R/scripts/z4_fechas.py" || true)
  if [ -n "$futuras" ]; then
    echo "== ⚠ Fecha futura en líneas añadidas (¿plazo o error? Un hecho nunca lleva fecha futura):"
    printf '%s\n' "$futuras"
  fi
fi

sinsubir=$(git log --format='%h %an %s' '@{u}..HEAD')
if [ -n "$sinsubir" ]; then
  echo "== Commits sin subir (también se suben):"
  printf '%s\n' "$sinsubir"
  git diff --stat '@{u}' HEAD
fi
huella=$( { cat "$TMP/locales" 2>/dev/null || true; git diff --cached --full-index --binary '@{u}'; } | sha256sum | cut -c1-12)

if [ "$SI" = 0 ]; then
  echo "Huella: $huella"
  deshaz_repo
  EN_MARCHA=0
  [ "$CAMBIOS_LOCALES" = 0 ] && echo "== Servidor: sin cambios"
  echo "Modo prueba: no se ha tocado nada. Para aplicarlo, con el OK de Carlos a este cambio: $0 --si [\"mensaje\"] --huella $huella"
  exit 0
fi

if [ "$huella" != "$HUELLA" ]; then
  echo "ALTO: la huella ha cambiado entre la comprobación y el commit ($huella, no $HUELLA); no se sube nada." >&2
  deshaz_repo
  EN_MARCHA=0
  exit 1
fi
if ! git diff --cached --quiet; then
  git commit -q -m "$MENSAJE"
fi
EN_MARCHA=0   # desde aquí hay commit: ya no hay nada que deshacer
git push -q || { trae && git push -q; }
# Comprueba que el remoto tiene de verdad lo mismo que el repo local.
git fetch -q
if [ "$(git rev-parse HEAD)" != "$(git rev-parse '@{u}')" ] || [ -n "$(git status --porcelain -- "${P[@]}")" ]; then
  echo "ERROR: el push no ha quedado confirmado (local y remoto distintos o cambios sin commit en lo respaldado):" >&2
  git status -sb >&2
  exit 1
fi
# La base de la fusión se guarda solo con el push confirmado: si se guardara antes y el commit
# o el push fallaran, la siguiente ejecución daría por borrado lo que no llegó a subirse.
mkdir -p "$BASE"
cp global/CLAUDE.md global/settings.json "$BASE/"
for x in skills output-styles; do
  rm -rf "${BASE:?}/$x"
  if [ -d "global/$x" ]; then cp -r "global/$x" "$BASE/"; fi
done
echo "Hecho y subido: $(git log -1 --format='%h %s')"
