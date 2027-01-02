#!/bin/bash
# z4-instala-cuota-barra.sh — instala en agent-hz498 la barra de estado de z4-cuota (statusLine en la política
# gestionada), para que cada sesión interactiva guarde el gasto de la cuota del plan (decisión de Carlos, 2-ene-2027).
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly y, con eso,
# Claude Code ignora la statusLine de ~/.claude/settings.json (https://code.claude.com/docs/en/statusline).
#
# Qué hace, en orden (si un paso falla, para y dice qué ha quedado cambiado y qué no):
#   1. Comprueba que lo ejecuta root, que están los dos .py junto a él y que compilan.
#   2. Comprueba que ningún otro fichero de la política define ya statusLine (se mezclarían).
#   3. Copia z4-cuota.py y z4-cuota-prueba.py a un directorio provisional de root junto a /usr/local/lib/z4-cuota/
#      y pasa ahí, como agent, la batería completa de pruebas y la orden exacta de la barra (también como
#      telegram_agent, que recibe la misma política). La versión que ya hubiera instalada no se toca hasta aquí.
#   4. Activa la copia en /usr/local/lib/z4-cuota/ con rename (atómico); la versión anterior, si era distinta,
#      queda en z4-cuota.py.anterior (comprobada con cmp antes de activar nada). Repite la prueba de la barra en la
#      ruta definitiva, como agent y como telegram_agent.
#   5. Escribe /etc/claude-code/managed-settings.d/z4-cuota-barra.json con rename (nunca a medias). Si ya estaba
#      igual, no lo toca; si era distinto, enseña la diferencia y guarda el viejo en /usr/local/lib/z4-cuota/.
#
# La política vale para todos los usuarios que usan Claude Code aquí (agent y telegram_agent): cada uno guarda su
# dato en su propio ~/.local/state/z4-cuota/ultimo.json. La consulta de agent solo lee el de agent.
#
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   0) sudo -v   (aparte: el script no lleva sudo dentro)
#   1) Copia de los tres ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-cuota-barra.sh \
#             ~agent/claude-config/agent-hz498/scripts/z4-cuota.py \
#             ~agent/claude-config/agent-hz498/scripts/z4-cuota-prueba.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*cuota*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-cuota-barra.sh
#   Se puede repetir (idempotente): también es la forma de actualizar z4-cuota.py.
# Deshacer (primero la política, para que no apunte a un script que ya no está; borra también las copias .anterior):
#   sudo rm -f /etc/claude-code/managed-settings.d/z4-cuota-barra.json && sudo rm -rf /usr/local/lib/z4-cuota
#   Volver solo a la versión anterior del script (si la hay):
#   sudo mv /usr/local/lib/z4-cuota/z4-cuota.py.anterior /usr/local/lib/z4-cuota/z4-cuota.py
#   Volver a la política anterior (si la había y era distinta):
#   sudo install -m 644 -o root -g root /usr/local/lib/z4-cuota/z4-cuota-barra.json.anterior \
#        /etc/claude-code/managed-settings.d/z4-cuota-barra.json
#   No borra el dato guardado de cada usuario (~/.local/state/z4-cuota/).
# Pruebas sin root: z4-instala-cuota-barra-prueba.sh (modo prueba: Z4_CUOTA_INSTALA_PRUEBA=1 con Z4_CUOTA_DEST y
# Z4_CUOTA_POLITICAS en un temporal; como root, el modo prueba se niega, y fuera de él esas variables no cuentan).
set -euo pipefail
umask 022

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=/usr/local/lib/z4-cuota
POLITICAS=/etc/claude-code/managed-settings.d
MODO_PRUEBA=0
if [ "${Z4_CUOTA_INSTALA_PRUEBA:-0}" = 1 ]; then
  MODO_PRUEBA=1
  DEST=${Z4_CUOTA_DEST:-$DEST}
  POLITICAS=${Z4_CUOTA_POLITICAS:-$POLITICAS}
else
  PATH=/usr/sbin:/usr/bin:/sbin:/bin   # entorno fijo para root; el guion de pruebas necesita su TMPDIR
  export PATH
  unset TMPDIR
fi
POLITICA_PRINCIPAL="$(dirname "$POLITICAS")/managed-settings.json"
NOMBRE=z4-cuota-barra.json
PY=/usr/bin/python3
ORDEN="$PY -I -B $DEST/z4-cuota.py --barra"
ESPERADA="Cuota 5 h: 23 % · 7 d: 41 %"
NUEVO=""
TEMPS=()
PASO=0
SCRIPT_ACTIVADO=0    # 1 cuando el z4-cuota.py nuevo ya está en $DEST
HAY_ANTERIOR=0       # 1 cuando esta ejecución ha guardado z4-cuota.py.anterior
POLITICA_ESCRITA=0   # 1 cuando la política nueva ya está en su sitio

muere() { echo "ERROR: $*" >&2; exit 1; }

limpiar() {
  local rc=$? t
  set +e   # con -e, un rm que falla cortaría la limpieza y el aviso (visto en la prueba 7a)
  [ -z "$NUEVO" ] || rm -rf "$NUEVO"
  [ ! -e "$POLITICAS/.$NOMBRE.nuevo" ] || rm -f "$POLITICAS/.$NOMBRE.nuevo"
  for t in "${TEMPS[@]}"; do rm -rf "$t"; done
  [ "$rc" -ne 0 ] || return 0
  echo "Se ha parado en el paso $PASO (código $rc)." >&2
  if [ "$POLITICA_ESCRITA" = 1 ]; then
    echo "La política SÍ se ha escrito ($POLITICAS/$NOMBRE) y el script nuevo está activo; ha fallado después." >&2
  elif [ "$SCRIPT_ACTIVADO" = 1 ]; then
    echo "El z4-cuota.py nuevo YA está activo en $DEST (pasó las pruebas en la copia provisional); la política no se ha escrito ni cambiado." >&2
    if [ "$HAY_ANTERIOR" = 1 ]; then
      echo "Si ya había una política, lo está usando. Para volver al anterior: mv $DEST/z4-cuota.py.anterior $DEST/z4-cuota.py" >&2
    else
      echo "No había una versión anterior distinta que recuperar." >&2
    fi
  else
    echo "No ha cambiado nada activo: ni el script instalado ni la política." >&2
  fi
  echo "Pásale esta salida a Claude." >&2
}

# guarda_anterior ORIGINAL COPIA -> copia completa y comprobada con cmp; si no, para antes de activar nada
guarda_anterior() {
  TEMPS+=("$2.nuevo")
  install -m 644 -o root -g root "$1" "$2.nuevo" || muere "No se puede copiar $1 a $2.nuevo (¿disco lleno?)."
  cmp -s "$1" "$2.nuevo" || muere "La copia $2.nuevo no es igual a $1 (¿disco lleno?)."
  mv -f "$2.nuevo" "$2"
}

# comprueba_barra USUARIO RUTA_PY -> 0 si la barra pinta lo esperado y guarda el estado (en un temporal).
# El temporal lo crea root y se lo da al usuario: root nunca borra una ruta que le dicte otro usuario.
comprueba_barra() {
  local u=$1 py=$2 dir ahora salida
  dir=$(mktemp -d) || return 1
  TEMPS+=("$dir")
  chown "$u": "$dir" || return 1
  ahora=$(date +%s)
  salida=$(printf '{"session_id":"prueba-instalador","rate_limits":{"five_hour":{"used_percentage":23.4,"resets_at":%d},"seven_day":{"used_percentage":41.2,"resets_at":%d}}}' \
             $((ahora + 3600)) $((ahora + 86400)) \
           | runuser -u "$u" -- env Z4_CUOTA_ESTADO="$dir/ultimo.json" "$PY" -I -B "$py" --barra) || true
  echo "   como $u: «$salida»"
  [ "$salida" = "$ESPERADA" ] && [ -s "$dir/ultimo.json" ]
}

principal() {
  if [ "$MODO_PRUEBA" = 1 ]; then
    [ "$(id -u)" -ne 0 ] || muere "El modo prueba (Z4_CUOTA_INSTALA_PRUEBA=1) no se ejecuta como root."
    case "$DEST|$POLITICAS" in
      /usr/*|/etc/*|*"|/usr/"*|*"|/etc/"*) muere "En modo prueba, Z4_CUOTA_DEST y Z4_CUOTA_POLITICAS van a un temporal.";;
    esac
  else
    [ "$(id -u)" -eq 0 ] || muere "Hay que ejecutarlo como root (con sudo)."
  fi
  trap limpiar EXIT
  trap 'exit 130' INT    # con una señal, el trap EXIT vería $?=0 y no diría en qué paso ha parado
  trap 'exit 143' TERM
  trap 'exit 129' HUP
  cd /   # las órdenes como agent no heredan un directorio que no pueden leer (p. ej. /root)

  PASO=1; echo "== 1. Ficheros y usuarios"
  local f u usuarios=()
  for f in z4-cuota.py z4-cuota-prueba.py; do
    [ -f "$AQUI/$f" ] || muere "Falta $AQUI/$f (copia los tres ficheros, paso 1 de la cabecera)."
    "$PY" -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/$f" \
      || muere "$f no compila."
  done
  id -u agent >/dev/null 2>&1 || muere "No existe el usuario agent."
  usuarios=(agent)
  if id -u telegram_agent >/dev/null 2>&1; then usuarios+=(telegram_agent); fi
  [ -d "$(dirname "$DEST")" ] || muere "No existe $(dirname "$DEST")."
  echo "   bien (se probará como: ${usuarios[*]})"

  PASO=2; echo "== 2. ¿Otro fichero de la política define ya statusLine?"
  "$PY" -I -c '
import json, os, sys
propio, choques = os.path.abspath(sys.argv[1]), []
for f in sys.argv[2:]:
    if os.path.abspath(f) == propio or not os.path.isfile(f):
        continue
    try:
        d = json.load(open(f))
    except Exception as e:
        print(f"   aviso: no se puede leer {f} ({type(e).__name__}); no se mira")
        continue
    if isinstance(d, dict) and "statusLine" in d:
        choques.append(f)
if choques:
    print("   ya la define: " + ", ".join(choques), file=sys.stderr)
    sys.exit(1)
' "$POLITICAS/$NOMBRE" "$POLITICA_PRINCIPAL" "$POLITICAS"/*.json \
    || muere "Otro fichero de la política ya define statusLine: se mezclarían. Hay que decidir cuál queda."
  echo "   no"

  PASO=3; echo "== 3. Copia provisional y pruebas (la versión instalada, si la hay, no se toca)"
  NUEVO=$(mktemp -d "$DEST.nuevo.XXXXXX") || muere "No se puede crear el directorio provisional junto a $DEST."
  chmod 755 "$NUEVO"
  install -m 755 -o root -g root "$AQUI/z4-cuota.py" "$NUEVO/z4-cuota.py"
  install -m 644 -o root -g root "$AQUI/z4-cuota-prueba.py" "$NUEVO/z4-cuota-prueba.py"
  local salida
  if ! salida=$(runuser -u agent -- "$PY" -I -B "$NUEVO/z4-cuota-prueba.py" </dev/null 2>&1); then
    printf '%s\n' "$salida" | grep -v '^OK ' | tail -n 20 >&2
    muere "La batería de pruebas de z4-cuota no ha pasado."
  fi
  echo "   batería como agent: $(printf '%s\n' "$salida" | tail -n 1)"
  for u in "${usuarios[@]}"; do
    comprueba_barra "$u" "$NUEVO/z4-cuota.py" || muere "La barra no sale bien como $u (debe ser «$ESPERADA»)."
  done

  PASO=4; echo "== 4. Activar el script en $DEST"
  install -d -m 755 -o root -g root "$DEST"
  if [ -f "$DEST/z4-cuota.py" ] && ! cmp -s "$DEST/z4-cuota.py" "$NUEVO/z4-cuota.py"; then
    guarda_anterior "$DEST/z4-cuota.py" "$DEST/z4-cuota.py.anterior"
    HAY_ANTERIOR=1
    echo "   la versión anterior queda en $DEST/z4-cuota.py.anterior"
  fi
  for f in z4-cuota.py z4-cuota-prueba.py; do
    if cmp -s "$NUEVO/$f" "$DEST/$f"; then
      echo "   $f ya estaba igual: no se toca"
    else
      mv -f "$NUEVO/$f" "$DEST/$f"
      [ "$f" != z4-cuota.py ] || SCRIPT_ACTIVADO=1
    fi
  done
  rm -rf "$NUEVO"
  NUEVO=""
  for u in "${usuarios[@]}"; do
    comprueba_barra "$u" "$DEST/z4-cuota.py" || muere "La barra no sale bien como $u desde $DEST."
  done

  PASO=5; echo "== 5. Política $POLITICAS/$NOMBRE"
  local json
  json=$(mktemp "$DEST/.politica.XXXXXX")   # en un directorio de root: nadie lo cambia entre validar e instalar
  TEMPS+=("$json")
  "$PY" -I -c 'import json, sys; print(json.dumps({"statusLine": {"type": "command", "command": sys.argv[1]}}, indent=2))' \
    "$ORDEN" > "$json"
  "$PY" -I -c 'import json, sys; d = json.load(open(sys.argv[1])); assert d == {"statusLine": {"type": "command", "command": sys.argv[2]}}' \
    "$json" "$ORDEN"
  if [ -f "$POLITICAS/$NOMBRE" ] && cmp -s "$json" "$POLITICAS/$NOMBRE"; then
    echo "   ya estaba igual: no se toca"
  else
    if [ -f "$POLITICAS/$NOMBRE" ]; then
      echo "   había una distinta; diferencia (- la vieja, + la nueva):"
      diff -u "$POLITICAS/$NOMBRE" "$json" | sed 's/^/     /' || true
      guarda_anterior "$POLITICAS/$NOMBRE" "$DEST/$NOMBRE.anterior"
      echo "   la vieja queda en $DEST/$NOMBRE.anterior"
    fi
    install -d -m 755 -o root -g root "$POLITICAS"
    install -m 644 -o root -g root "$json" "$POLITICAS/.$NOMBRE.nuevo"
    sync "$POLITICAS/.$NOMBRE.nuevo"   # a disco antes del rename: un corte de luz no deja un .json vacío
    mv -f "$POLITICAS/.$NOMBRE.nuevo" "$POLITICAS/$NOMBRE"
    POLITICA_ESCRITA=1
  fi

  ls -l "$DEST" "$POLITICAS/$NOMBRE"
  echo "Instalado. La línea «Cuota» sale en las sesiones interactivas nuevas después de su primera respuesta."
  echo "Deshacer: rm -f $POLITICAS/$NOMBRE && rm -rf $DEST (como root; primero la política)."
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
