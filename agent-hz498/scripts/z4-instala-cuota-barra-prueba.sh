#!/usr/bin/env bash
# z4-instala-cuota-barra-prueba.sh — pruebas de z4-instala-cuota-barra.sh sin root y sin tocar nada real.
# Carga una copia del instalador con source en modo prueba (Z4_CUOTA_INSTALA_PRUEBA=1), con los destinos
# (Z4_CUOTA_DEST, Z4_CUOTA_POLITICAS) y TMPDIR en un directorio temporal. Simula runuser (ejecuta como el usuario
# actual), install (quita -o/-g) y chown (no hace nada), y los tres apuntan la orden completa para comprobar CÓMO
# se llega al resultado (usuario, -I -B, directorio /, temporales de root, política por provisional + rename), no
# solo el estado final. python3 va de verdad; la batería real de z4-cuota, en los casos 1 y 2.
# Uso: bash z4-instala-cuota-barra-prueba.sh   (como agent, unos 40 s). Sale con 0 solo si pasan todos los casos.
# Z4_CUOTA_PRUEBA_INSTALADOR=<ruta> prueba otra copia del instalador (para la prueba de mutación).
# shellcheck disable=SC2016,SC2034  # las condiciones de ok() van entre comillas simples y las evalúa eval
set -uo pipefail
AQUI=$(cd "$(dirname "$0")" && pwd)
INST=${Z4_CUOTA_PRUEBA_INSTALADOR:-$AQUI/z4-instala-cuota-barra.sh}
[ "$(id -u)" -ne 0 ] || { echo "Estas pruebas no se ejecutan como root." >&2; exit 1; }
T=$(mktemp -d)
trap 'chmod -R u+w "$T" 2>/dev/null; rm -rf "$T"' EXIT
FALLOS=0
RC=0
ok() { if eval "$2"; then echo "BIEN  $1"; else echo "MAL   $1"; FALLOS=$((FALLOS + 1)); fi; }
REAL_LIB=/usr/local/lib/z4-cuota
REAL_JSON=/etc/claude-code/managed-settings.d/z4-cuota-barra.json
real_antes="$([ -e "$REAL_LIB" ] && echo s)$([ -e "$REAL_JSON" ] && echo s)"

# Carga del instalador en modo prueba, con runuser, install y chown simulados y apuntados.
# EXTRA (variable de entorno) se evalúa después: sirve para estropear una orden en un caso.
cat > "$T/carga.sh" <<'FIN'
. "$1"
runuser_falso() { printf '%s|%s\n' "$PWD" "$*" >> "$REG/runuser.log"; [ "$1" = -u ] && [ "$3" = -- ] || return 99; shift 3; "$@"; }
runuser() { runuser_falso "$@"; }
install_falso() {
  printf '%s\n' "$*" >> "$REG/install.log"
  local a=()
  while [ $# -gt 0 ]; do case $1 in -o|-g) shift 2;; *) a+=("$1"); shift;; esac; done
  command install "${a[@]}"
}
install() { install_falso "$@"; }
chown() { printf '%s\n' "$*" >> "$REG/chown.log"; }
eval "${EXTRA:-}"
principal
FIN

# entorno NOMBRE -> variables del modo prueba con destinos en $T/NOMBRE
entorno() {
  local c=$T/$1
  echo Z4_CUOTA_INSTALA_PRUEBA=1 "Z4_CUOTA_DEST=$c/lib/z4-cuota" "Z4_CUOTA_POLITICAS=$c/etc/claude-code/managed-settings.d" \
       "TMPDIR=$c/tmp" "REG=$c"
}

# fuentes NOMBRE [bat0|bat1|lenta] -> carpeta con copias del instalador y de los dos .py (batería real o falsa)
fuentes() {
  local d=$T/src-$1
  mkdir -p "$d"
  cp "$INST" "$d/z4-instala-cuota-barra.sh"
  cp "$AQUI/z4-cuota.py" "$AQUI/z4-cuota-prueba.py" "$d/"
  case ${2:-} in
    bat0) printf '%s\n' 'print("OK    caso falso")' 'print()' 'print("1/1 casos OK")' > "$d/z4-cuota-prueba.py";;
    bat1) printf '%s\n' 'import sys' 'print("OK    caso falso")' 'print("FALLO X1 caso falso")' 'print()' \
            'print("1/2 casos OK, 1 FALLO")' 'sys.exit(1)' > "$d/z4-cuota-prueba.py";;
    lenta) printf '%s\n' 'import time' 'time.sleep(30)' > "$d/z4-cuota-prueba.py";;
  esac
  echo "$d"
}

# caso NOMBRE -> prepara $T/NOMBRE como si fuera el sistema: lib/, etc/claude-code/ con su política y tmp/
caso() {
  local c=$T/$1
  mkdir -p "$c/lib" "$c/tmp" "$c/etc/claude-code/managed-settings.d"
  [ -e "$c/etc/claude-code/managed-settings.json" ] \
    || echo '{"allowManagedHooksOnly": true, "permissions": {"deny": []}}' > "$c/etc/claude-code/managed-settings.json"
  [ -e "$c/etc/claude-code/managed-settings.d/z4-hook-x.json" ] \
    || echo '{"hooks": {"Stop": [{"hooks": [{"type": "command", "command": "true"}]}]}}' \
         > "$c/etc/claude-code/managed-settings.d/z4-hook-x.json"
  rm -f "$c/runuser.log" "$c/install.log" "$c/chown.log"
}

# corre NOMBRE SRC [EXTRA] -> ejecuta el instalador de SRC en modo prueba; deja RC y $T/NOMBRE/salida
corre() {
  local c=$T/$1
  # shellcheck disable=SC2046  # entorno devuelve palabras sin espacios
  env $(entorno "$1") EXTRA="${3:-}" bash "$T/carga.sh" "$2/z4-instala-cuota-barra.sh" > "$c/salida" 2>&1
  RC=$?
}

# senal NOMBRE SRC SEÑAL -> lo lanza en su propio grupo de procesos, espera a que la batería arranque (paso 3)
# y manda la señal al grupo, como un Ctrl-C o un kill. Un proceso en segundo plano hereda SIGINT ignorado:
# el lanzador lo devuelve a su valor por defecto antes de ejecutar bash.
senal() {
  local c=$T/$1 pid i
  # shellcheck disable=SC2046
  env $(entorno "$1") /usr/bin/python3 -I -c 'import os, signal, sys
signal.signal(signal.SIGINT, signal.SIG_DFL); signal.signal(signal.SIGQUIT, signal.SIG_DFL); os.setsid()
os.execvp(sys.argv[1], sys.argv[1:])' bash "$T/carga.sh" "$2/z4-instala-cuota-barra.sh" > "$c/salida" 2>&1 &
  pid=$!
  for i in $(seq 100); do grep -q 'z4-cuota-prueba.py' "$c/runuser.log" 2>/dev/null && break; sleep 0.1; done
  sleep 0.5
  kill -"$3" -- -"$pid"
  wait "$pid"
  RC=$?
  echo "      (señal $3 tras $i intentos de espera: rc $RC)"
}

# limpio NOMBRE -> no quedan provisionales (directorio, política, .anterior.nuevo, .politica.*) ni temporales
limpio() {
  local c=$T/$1
  ! compgen -G "$c/lib/z4-cuota.nuevo.*" >/dev/null \
    && ! compgen -G "$c/lib/z4-cuota/.politica.*" >/dev/null \
    && ! compgen -G "$c/lib/z4-cuota/*.anterior.nuevo" >/dev/null \
    && [ ! -e "$c/etc/claude-code/managed-settings.d/.z4-cuota-barra.json.nuevo" ] \
    && [ -z "$(ls -A "$c/tmp")" ]
}

# registro NOMBRE [pol|sinpol] -> CÓMO se ha hecho, según lo apuntado por runuser, install y chown:
#  - runuser: solo estas órdenes, todas desde /: la batería como agent sobre la copia provisional y la barra
#    (env Z4_CUOTA_ESTADO=… python3 -I -B … --barra) como agent y como telegram_agent, en la copia provisional
#    y en la ruta definitiva; cada estado, en un temporal creado por «root» (en TMPDIR), dado con chown al usuario
#    y borrado al terminar.
#  - install: siempre con -o root -g root; nunca directamente a la política ni a un .anterior; con «pol», la
#    política pasa por .z4-cuota-barra.json.nuevo.
registro() {
  local c=$T/$1
  /usr/bin/python3 -I - "$c" "${2:-pol}" <<'FIN'
import os, re, sys
c, modo = sys.argv[1], sys.argv[2]
lib, tmp, pol = c + "/lib", c + "/tmp", c + "/etc/claude-code/managed-settings.d"
lee = lambda n: open(os.path.join(c, n)).read().splitlines() if os.path.exists(os.path.join(c, n)) else []
ru, ins, ch = lee("runuser.log"), lee("install.log"), lee("chown.log")
py = re.escape("/usr/bin/python3 -I -B ")
prov = re.escape(lib) + r"/z4-cuota\.nuevo\.[A-Za-z0-9]{6}/"
defi = re.escape(lib + "/z4-cuota/")
mal = []
bat = re.compile(r"/\|-u agent -- " + py + prov + r"z4-cuota-prueba\.py")
barras = {}
for u in ("agent", "telegram_agent"):
    for ruta, nombre in ((prov, "provisional"), (defi, "definitiva")):
        barras[(u, nombre)] = re.compile(r"/\|-u " + u + r" -- env Z4_CUOTA_ESTADO=(" + re.escape(tmp)
                                         + r"/tmp\.[A-Za-z0-9]+)/ultimo\.json " + py + ruta + r"z4-cuota\.py --barra")
if sum(bool(bat.fullmatch(l)) for l in ru) != 1:
    mal.append("la batería no aparece una vez como agent con -I -B sobre la copia provisional desde /")
for (u, nombre), rx in barras.items():
    hits = [m for m in (rx.fullmatch(l) for l in ru) if m]
    if len(hits) != 1:
        mal.append(f"barra como {u} en la ruta {nombre}: {len(hits)} veces (debe ser 1)")
    for m in hits:
        d = m.group(1)
        if f"{u}: {d}" not in ch:
            mal.append(f"el estado {d} no se ha dado con chown a {u}")
        if os.path.exists(d):
            mal.append(f"el estado {d} no se ha borrado")
for l in ru:
    if not bat.fullmatch(l) and not any(rx.fullmatch(l) for rx in barras.values()):
        mal.append("orden de runuser no prevista: " + l)
for l in ins:
    if "-o root -g root" not in l:
        mal.append("install sin -o root -g root: " + l)
    dest = l.split()[-1]
    if dest == pol + "/z4-cuota-barra.json":
        mal.append("la política se escribe directamente en su ruta final: " + l)
    if dest.endswith(".anterior"):
        mal.append("un .anterior se escribe directamente, sin .nuevo y cmp: " + l)
if modo == "pol" and sum(l.split()[-1] == pol + "/.z4-cuota-barra.json.nuevo" for l in ins) != 1:
    mal.append("la política no pasa una vez por .z4-cuota-barra.json.nuevo")
for m in mal:
    print("      ·", m)
sys.exit(1 if mal else 0)
FIN
}

# politica_ok NOMBRE -> el JSON es exactamente el esperado y su orden funciona por shell como la lanzaría Claude Code
politica_ok() {
  local c=$T/$1 j cmd salida
  j=$(pol "$1")
  /usr/bin/python3 -I -c 'import json, sys; d = json.load(open(sys.argv[1]))
assert d == {"statusLine": {"type": "command", "command": "/usr/bin/python3 -I -B " + sys.argv[2] + "/z4-cuota.py --barra"}}, d' \
    "$j" "$c/lib/z4-cuota" || return 1
  cmd=$(/usr/bin/python3 -I -c 'import json, sys; print(json.load(open(sys.argv[1]))["statusLine"]["command"])' "$j")
  mkdir -p "$c/estado-real"
  salida=$(printf '{"rate_limits":{"five_hour":{"used_percentage":10,"resets_at":%d},"seven_day":{"used_percentage":20,"resets_at":%d}}}' \
             $(($(date +%s) + 3600)) $(($(date +%s) + 86400)) \
           | Z4_CUOTA_ESTADO="$c/estado-real/ultimo.json" sh -c "$cmd")
  [ "$salida" = "Cuota 5 h: 10 % · 7 d: 20 %" ] && [ -s "$c/estado-real/ultimo.json" ]
}

permisos() { stat -c %a "$1"; }
huella() { stat -c '%i %Y %s' "$1"; }   # inodo, mtime y tamaño: cambia si se reescribe (rename)
pol() { echo "$T/$1/etc/claude-code/managed-settings.d/z4-cuota-barra.json"; }
py_de() { echo "$T/$1/lib/z4-cuota/z4-cuota.py"; }

# instalada NOMBRE -> deja $T/NOMBRE con una instalación buena (batería falsa), para probar actualizaciones
instalada() { caso "$1"; corre "$1" "$SB"; [ $RC -eq 0 ] || echo "      (no se ha podido preparar $1)"; caso "$1"; }

S=$(fuentes real)        # batería real
SB=$(fuentes falsa bat0) # batería falsa que pasa
SN=$(fuentes nueva bat0); echo "# cambio de prueba" >> "$SN/z4-cuota.py"   # una versión nueva de z4-cuota.py

echo "== 1. Instalación limpia (batería real)"
caso c1; corre c1 "$S"
ok "sale con 0" '[ $RC -eq 0 ]'
ok "la batería real ha pasado en la copia provisional" 'grep -qE "batería como agent: ([0-9]+)/\1 casos OK" "$T/c1/salida"'
ok "órdenes: batería y barra como cada usuario, con -I -B, desde /, temporales de root; política por .nuevo" 'registro c1'
ok "política exacta y su orden funciona por shell" 'politica_ok c1'
ok "permisos: dir 755, script 755, pruebas 644, política 644" \
   '[ "$(permisos "$T/c1/lib/z4-cuota")$(permisos "$(py_de c1)")$(permisos "$T/c1/lib/z4-cuota/z4-cuota-prueba.py")$(permisos "$(pol c1)")" = 755755644644 ]'
ok "copias idénticas a las fuentes" 'cmp -s "$S/z4-cuota.py" "$(py_de c1)" && cmp -s "$S/z4-cuota-prueba.py" "$T/c1/lib/z4-cuota/z4-cuota-prueba.py"'
ok "sin .anterior en una instalación limpia" '! compgen -G "$T/c1/lib/z4-cuota/*.anterior" >/dev/null'
ok "no deja provisionales ni temporales" 'limpio c1'
ok "no toca los otros ficheros de la política" '[ "$(ls "$T/c1/etc/claude-code/managed-settings.d")" = "$(printf "z4-cuota-barra.json\nz4-hook-x.json")" ]'

echo "== 2. Reinstalación igual (batería real)"
h_pol=$(huella "$(pol c1)"); h_py=$(huella "$(py_de c1)")
caso c1; corre c1 "$S"
ok "sale con 0 y dice que la política ya estaba igual" '[ $RC -eq 0 ] && grep -q "ya estaba igual: no se toca" "$T/c1/salida"'
ok "órdenes como en el caso 1 (sin escribir la política)" 'registro c1 sinpol'
ok "ni la política ni el script se reescriben (mismo inodo y fecha), sin .anterior" \
   '[ "$(huella "$(pol c1)")" = "$h_pol" ] && [ "$(huella "$(py_de c1)")" = "$h_py" ] && ! compgen -G "$T/c1/lib/z4-cuota/*.anterior" >/dev/null'
ok "no deja provisionales ni temporales" 'limpio c1'

echo "== 3. Actualizar z4-cuota.py"
instalada c3; cp "$(py_de c3)" "$T/viejo3.py"; h3=$(huella "$(pol c3)")
corre c3 "$SN"
ok "sale con 0; versión nueva activa y la vieja en .anterior" 'cmp -s "$SN/z4-cuota.py" "$(py_de c3)" && cmp -s "$T/viejo3.py" "$(py_de c3).anterior"'
ok "la política sigue igual y sin reescribir" '[ "$(huella "$(pol c3)")" = "$h3" ] && politica_ok c3'
ok "órdenes correctas; el .anterior pasa por .nuevo" 'registro c3 sinpol && grep -q "z4-cuota.py.anterior.nuevo$" "$T/c3/install.log"'
ok "no deja provisionales ni temporales" 'limpio c3'

echo "== 4. Pruebas de z4-cuota que fallan"
S4=$(fuentes falla bat1)
caso c4; corre c4 "$S4"
ok "instalación limpia: error en el paso 3, lo dice y enseña el caso que falla" \
   '[ $RC -ne 0 ] && grep -q "no ha pasado" "$T/c4/salida" && grep -q "paso 3" "$T/c4/salida" && grep -q "FALLO X1" "$T/c4/salida"'
ok "instalación limpia: ni política ni script, y dice que no ha cambiado nada" \
   '[ ! -e "$(pol c4)" ] && [ ! -e "$T/c4/lib/z4-cuota" ] && grep -q "No ha cambiado nada activo" "$T/c4/salida" && limpio c4'
instalada c4b; echo "# otro cambio" >> "$S4/z4-cuota.py"; cp "$(py_de c4b)" "$T/antes4.py"; h4=$(huella "$(pol c4b)")
corre c4b "$S4"
ok "sobre una instalada: error; script y política intactos; sin provisionales" \
   '[ $RC -ne 0 ] && cmp -s "$T/antes4.py" "$(py_de c4b)" && [ "$(huella "$(pol c4b)")" = "$h4" ] && limpio c4b'

echo "== 5. La barra no hace lo que debe (batería falsa que pasa)"
S5=$(fuentes barra bat0); sed -i 's/print("Cuota " + /print("Kuota " + /' "$S5/z4-cuota.py"
caso c5; corre c5 "$S5"
ok "pinta otra cosa: error, sin política ni script" \
   'grep -q Kuota "$S5/z4-cuota.py" && [ $RC -ne 0 ] && grep -q "La barra no sale bien como agent" "$T/c5/salida" && [ ! -e "$(pol c5)" ] && [ ! -e "$T/c5/lib/z4-cuota" ] && limpio c5'
S5b=$(fuentes sinestado bat0); sed -i 's/escribir_estado(fusionar(/(fusionar(/' "$S5b/z4-cuota.py"
caso c5b; corre c5b "$S5b"
ok "pinta bien pero no guarda ultimo.json: error, sin política ni script" \
   'grep -q "(fusionar(" "$S5b/z4-cuota.py" && grep -q "«Cuota 5 h: 23 % · 7 d: 41 %»" "$T/c5b/salida" && [ $RC -ne 0 ] && [ ! -e "$(pol c5b)" ] && [ ! -e "$T/c5b/lib/z4-cuota" ] && limpio c5b'

echo "== 6. z4-cuota.py que no compila"
S6=$(fuentes rota bat0); echo "def roto(:" >> "$S6/z4-cuota.py"
caso c6; corre c6 "$S6"
ok "error en el paso 1, sin instalar nada" '[ $RC -ne 0 ] && grep -q "z4-cuota.py no compila" "$T/c6/salida" && [ ! -e "$(pol c6)" ] && [ ! -e "$T/c6/lib/z4-cuota" ] && limpio c6'

echo "== 7. Destino sin permisos"
# install -d cambia el modo de un directorio propio existente (medido): se corta el acceso al de encima
caso c7a; chmod 000 "$T/c7a/etc/claude-code"; corre c7a "$SB"
chmod 755 "$T/c7a/etc/claude-code"
ok "política sin permisos: error en el paso 5, dice que el script nuevo ya está activo, sin política ni provisional" \
   '[ $RC -ne 0 ] && grep -q "Se ha parado en el paso 5" "$T/c7a/salida" && grep -q "YA está activo" "$T/c7a/salida" && [ ! -e "$(pol c7a)" ] && limpio c7a'
caso c7b; chmod 555 "$T/c7b/lib"; corre c7b "$SB"
chmod 755 "$T/c7b/lib"
ok "lib sin permisos: error en el paso 3, sin instalar nada" \
   '[ $RC -ne 0 ] && grep -q "No se puede crear el directorio provisional" "$T/c7b/salida" && [ ! -e "$(pol c7b)" ] && [ ! -e "$T/c7b/lib/z4-cuota" ] && limpio c7b'

echo "== 8. Política previa distinta"
caso c8; echo '{"statusLine": {"type": "command", "command": "echo viejo"}}' > "$(pol c8)"
cp "$(pol c8)" "$T/pol-vieja.json"; corre c8 "$SB"
ok "sale con 0, enseña la diferencia" '[ $RC -eq 0 ] && grep -q "había una distinta" "$T/c8/salida" && grep -q "echo viejo" "$T/c8/salida"'
ok "política nueva correcta y la vieja guardada (por .nuevo) fuera de la política" \
   'politica_ok c8 && cmp -s "$T/pol-vieja.json" "$T/c8/lib/z4-cuota/z4-cuota-barra.json.anterior" && grep -q "z4-cuota-barra.json.anterior.nuevo$" "$T/c8/install.log"'
ok "órdenes correctas y sin provisionales" 'registro c8 && limpio c8'

echo "== 9. Otro fichero de la política ya define statusLine"
caso c9; echo '{"statusLine": {"type": "command", "command": "echo otra"}}' > "$T/c9/etc/claude-code/managed-settings.d/z4-otra.json"
corre c9 "$SB"
ok "en managed-settings.d: se niega en el paso 2, sin instalar nada" '[ $RC -ne 0 ] && grep -q "z4-otra.json" "$T/c9/salida" && [ ! -e "$(pol c9)" ] && [ ! -e "$T/c9/lib/z4-cuota" ] && limpio c9'
caso c9b; echo '{"allowManagedHooksOnly": true, "statusLine": {"type": "command", "command": "echo otra"}}' > "$T/c9b/etc/claude-code/managed-settings.json"
corre c9b "$SB"
ok "en managed-settings.json: se niega igual" '[ $RC -ne 0 ] && grep -q "managed-settings.json" "$T/c9b/salida" && [ ! -e "$(pol c9b)" ] && limpio c9b'

echo "== 10. Usuario que no es root y variables fuera del modo prueba"
out=$(env -u Z4_CUOTA_INSTALA_PRUEBA Z4_CUOTA_DEST="$T/c10/lib" Z4_CUOTA_POLITICAS="$T/c10/pol" bash "$SB/z4-instala-cuota-barra.sh" 2>&1); RC=$?
ok "sin modo prueba: se niega con 1" '[ $RC -eq 1 ] && grep -q "Hay que ejecutarlo como root" <<<"$out" && [ ! -e "$T/c10" ]'
out=$(env -u Z4_CUOTA_INSTALA_PRUEBA Z4_CUOTA_DEST=/x Z4_CUOTA_POLITICAS=/y TMPDIR=/z PATH="/z/bin:$PATH" \
      bash -c '. "$1"; printf "%s|%s|%s|%s\n" "$DEST" "$POLITICAS" "${TMPDIR-sin}" "$PATH"' _ "$SB/z4-instala-cuota-barra.sh" 2>&1)
ok "fuera del modo prueba, Z4_CUOTA_DEST/POLITICAS no cuentan, TMPDIR se quita y PATH queda fijo" \
   '[ "$out" = "/usr/local/lib/z4-cuota|/etc/claude-code/managed-settings.d|sin|/usr/sbin:/usr/bin:/sbin:/bin" ]'
out=$(Z4_CUOTA_INSTALA_PRUEBA=1 bash "$SB/z4-instala-cuota-barra.sh" 2>&1); RC=$?
ok "modo prueba con las rutas reales: se niega con 1" '[ $RC -eq 1 ] && grep -q "van a un temporal" <<<"$out"'
caso c10c; corre c10c "$SB" 'id() { [ "$1" = -u ] && [ $# -eq 1 ] && { echo 0; return; }; command id "$@"; }'
ok "modo prueba como root (id simulado): se niega con 1 sin instalar nada" '[ $RC -eq 1 ] && grep -q "no se ejecuta como root" "$T/c10c/salida" && [ ! -e "$T/c10c/lib/z4-cuota" ]'
caso c10d
# shellcheck disable=SC2046
out=$(env $(entorno c10d) bash "$SB/z4-instala-cuota-barra.sh" 2>&1); RC=$?
ok "modo prueba sin simular install (chown a root): falla sin política y sin provisionales" '[ $RC -ne 0 ] && [ ! -e "$(pol c10d)" ] && limpio c10d'

echo "== 11. Señales durante el paso 3 (batería que tarda)"
SL=$(fuentes lenta lenta)
for s in TERM:143 HUP:129 INT:130; do
  caso "c11$s"; senal "c11$s" "$SL" "${s%%:*}"
  ok "SIG${s%%:*}: sale con ${s##*:}, dice que paró en el paso 3 sin cambiar nada; sin política, script ni provisionales" \
     '[ $RC -eq '"${s##*:}"' ] && grep -q "Se ha parado en el paso 3" "$T/c11$s/salida" && grep -q "No ha cambiado nada activo" "$T/c11$s/salida" && [ ! -e "$(pol "c11$s")" ] && [ ! -e "$T/c11$s/lib/z4-cuota" ] && limpio "c11$s"'
done

echo "== 12. Fallos después de activar (el aviso dice la verdad)"
instalada c12; cp "$(py_de c12)" "$T/viejo12.py"; h12=$(huella "$(pol c12)")
corre c12 "$SN" 'runuser() { case "$*" in *"/lib/z4-cuota/z4-cuota.py --barra") return 1;; esac; runuser_falso "$@"; }'
ok "falla la barra en la ruta definitiva al actualizar: dice que el nuevo YA está activo y cómo volver al .anterior" \
   '[ $RC -ne 0 ] && grep -q "paso 4" "$T/c12/salida" && grep -q "YA está activo" "$T/c12/salida" && grep -q "mv .*z4-cuota.py.anterior .*z4-cuota.py" "$T/c12/salida"'
ok "y es verdad: nuevo activo, viejo en .anterior, política intacta, sin provisionales" \
   'cmp -s "$SN/z4-cuota.py" "$(py_de c12)" && cmp -s "$T/viejo12.py" "$(py_de c12).anterior" && [ "$(huella "$(pol c12)")" = "$h12" ] && limpio c12'
caso c12b; corre c12b "$SB" 'ls() { return 1; }'
ok "falla algo después de escribir la política: dice que la política SÍ se ha escrito" \
   '[ $RC -ne 0 ] && grep -q "La política SÍ se ha escrito" "$T/c12b/salida" && politica_ok c12b'

echo "== 13. Copia .anterior que no se puede escribir o queda truncada (disco lleno)"
for modo in falla trunca; do
  instalada "c13$modo"; cp "$(py_de "c13$modo")" "$T/viejo13.py"; echo "anterior de antes" > "$(py_de "c13$modo").anterior"
  if [ "$modo" = falla ]; then
    x='install() { case "${!#}" in *.anterior.nuevo) return 1;; esac; install_falso "$@"; }'
  else
    x='install() { install_falso "$@" || return; case "${!#}" in *.anterior.nuevo) truncate -s 100 "${!#}";; esac; }'
  fi
  corre "c13$modo" "$SN" "$x"
  ok "$modo: para en el paso 4 sin activar nada y lo dice; script y .anterior de antes intactos; sin provisionales" \
     '[ $RC -ne 0 ] && grep -q "paso 4" "$T/c13$modo/salida" && grep -q "No ha cambiado nada activo" "$T/c13$modo/salida" && cmp -s "$T/viejo13.py" "$(py_de "c13$modo")" && [ "$(cat "$(py_de "c13$modo").anterior")" = "anterior de antes" ] && limpio "c13$modo"'
done
caso c13p; echo '{"statusLine": {"type": "command", "command": "echo viejo"}}' > "$(pol c13p)"; cp "$(pol c13p)" "$T/pol13.json"
corre c13p "$SB" 'install() { install_falso "$@" || return; case "${!#}" in *.anterior.nuevo) truncate -s 10 "${!#}";; esac; }'
ok "copia de la política vieja truncada: para en el paso 5, política vieja intacta, sin provisionales" \
   '[ $RC -ne 0 ] && grep -q "paso 5" "$T/c13p/salida" && grep -q "no es igual" "$T/c13p/salida" && cmp -s "$T/pol13.json" "$(pol c13p)" && limpio c13p'

ok "nada de lo real ha cambiado ($REAL_LIB, $REAL_JSON)" '[ "$([ -e "$REAL_LIB" ] && echo s)$([ -e "$REAL_JSON" ] && echo s)" = "$real_antes" ]'

echo
if [ "$FALLOS" -eq 0 ]; then echo "Todas las pruebas bien."; else
  echo "$FALLOS MAL. Salidas del instalador en cada caso:"
  for f in "$T"/*/salida; do echo "--- $f"; cat "$f"; done
fi
[ "$FALLOS" -eq 0 ]
