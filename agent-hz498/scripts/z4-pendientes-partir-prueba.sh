#!/usr/bin/env bash
# Pruebas del reparto de pendientes.md en un fichero por tarea (tarea-partir-pendientes.md, 29-dic-2026):
# z4-pendientes-partir.py, z4-pendientes (Zentralita), z4_prioridades.py y z4-cerebro-aviso, con el formato
# viejo y el nuevo. Trabaja sobre una copia de ~/work/.claude en una carpeta temporal: no toca nada real.
# Uso: agent-hz498/scripts/z4-pendientes-partir-prueba.sh [carpeta .claude de origen]   (por defecto ~/work/.claude)
set -uo pipefail
R=$(cd "$(dirname "$0")/../.." && pwd); ORIG=${1:-$HOME/work/.claude}
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
PARTIR=$R/agent-hz498/scripts/z4-pendientes-partir.py; NOMBRES=$R/agent-hz498/scripts/z4-pendientes-partir-nombres.tsv
mal=0; ok(){ if eval "$2"; then echo "BIEN  $1"; else echo "MAL   $1"; mal=$((mal+1)); fi; }
p(){ python3 -I "$PARTIR" "$@"; }
s(){ sha256sum < "$1" | cut -c1-64; }

# Copia de lo real (una foto: si otro chat escribe a la vez, da igual, la prueba usa la copia)
W=$T/work; mkdir -p "$W/.claude"; cp "$ORIG/pendientes.md" "$ORIG/prioridades.md" "$ORIG/estado.md" "$W/.claude/"
cp -r "$W/.claude" "$T/original"
# z4-pendientes con la carpeta cambiada: el viejo (el instalado hasta el 29-dic-2026, commit c677854; desde las 20:00 de
# ese día el instalado ya es el nuevo) y el nuevo (repo). Con los pendientes ya partidos, pasar de origen la copia de antes.
git -C "$R" show c677854:agent-hz498/telegram/z4-pendientes \
  | sed "s#^PEND=/home/agent/work/.claude/pendientes.md#PEND=$W/.claude/pendientes.md#" > "$T/pend-viejo"
sed "s#^DIR=/home/agent/work/.claude#DIR=$W/.claude#" "$R/agent-hz498/telegram/z4-pendientes" > "$T/pend-nuevo"
ok "z4-pendientes: las copias de prueba apuntan a la carpeta temporal" 'grep -q "^PEND=$W" "$T/pend-viejo" && grep -q "^DIR=$W" "$T/pend-nuevo"'
# z4-cerebro-aviso con HOME falso: solo el proyecto work, apuntando a la copia
H=$T/home; mkdir -p "$H/claude-config/scripts" "$H/claude-config/agent-hz498" "$H/.claude"
cp "$R/scripts/z4_proyectos.py" "$H/claude-config/scripts/"; echo agent-hz498 > "$H/claude-config/.servidor"
echo "work $W" > "$H/claude-config/agent-hz498/proyectos.txt"; cp "$HOME/.claude/CLAUDE.md" "$H/.claude/"
sed "s#^HOME = '/home/agent'#HOME = '$H'#" "$R/agent-hz498/scripts/z4-cerebro-aviso" > "$T/aviso"
sed "s#^HOME = '/home/agent'#HOME = '$H'#" "$HOME/.local/bin/z4-cerebro-aviso" > "$T/aviso-viejo"
aviso(){ HOME=$H python3 -I "$1" --simula | grep '^•' | sort; }
prio(){ python3 -I "$1" --work "$W" 2>&1; }
git -C "$R" show HEAD:scripts/z4_prioridades.py > "$T/prio-viejo.py"

echo "== Formato viejo: los scripts nuevos dan lo mismo que los de antes"
ok "z4-pendientes ver: los mismos títulos (los 100 primeros caracteres)" '[ "$(bash "$T/pend-viejo" ver | cut -d: -f2- | cut -c1-100 | md5sum)" = "$(bash "$T/pend-nuevo" ver | cut -d: -f3- | cut -c1-100 | md5sum)" ]'
for q in Zeguridad "Cloud 1" asana; do
  ok "z4-pendientes buscar «$q»: mismo recuento" '[ "$(bash "$T/pend-viejo" buscar "$q" 2>/dev/null | head -1 | grep -o "^Coincidencias: [0-9]*")" = "$(bash "$T/pend-nuevo" buscar "$q" 2>/dev/null | head -1 | grep -o "^Coincidencias: [0-9]*")" ]'
done
ok "z4-cerebro-aviso: los mismos avisos" '[ "$(aviso "$T/aviso-viejo")" = "$(aviso "$T/aviso")" ]'
ok "z4_prioridades: lo mismo" '[ "$(prio "$T/prio-viejo.py")" = "$(prio "$R/scripts/z4_prioridades.py")" ]'
antes_aviso=$(aviso "$T/aviso"); antes_buscar=$(bash "$T/pend-nuevo" buscar Zeguridad 2>/dev/null | head -1)

echo "== Piloto: 3 bloques"
out=$(p partir --work "$W" --nombres "$NOMBRES" --solo "Copias de antes de un parche" --solo "Zeguridad: funciones" --solo '`z4-caida-comprobar --esperar`' 2>&1); e=$?; echo "$out" | sed 's/^/   /'
ok "partir sale bien y deja 3 ficheros" '[ $e = 0 ] && [ "$(ls "$W/.claude"/pendientes-*.md | wc -l)" = 3 ]'
ok "cada fichero empieza por su título" 'head -1 "$W/.claude/pendientes-zeguridad.md" | grep -q "^## Zeguridad: funciones"'
ok "el bloque ya no está en pendientes.md" '! grep -q "^## Zeguridad" "$W/.claude/pendientes.md"'
ok "puntero cambiado en prioridades.md, con el título detrás" 'grep -q "pendientes-zeguridad.md → «Zeguridad: funciones de seguridad de los agentes»" "$W/.claude/prioridades.md"'
ok "puntero con «…» cambiado" 'grep -q "pendientes-z4-caida-comprobar-esperar.md → «\`z4-caida-comprobar --esperar\`…»" "$W/.claude/prioridades.md"'
ok "los demás punteros, igual" '[ "$(grep -c "pendientes → «" "$W/.claude/prioridades.md")" = "$(( $(grep -c "pendientes → «" "$T/original/prioridades.md") - 3 ))" ]'
ok "unir da lo mismo que el original (los tres ficheros)" 'p unir --work "$W" --a "$T/u1" >/dev/null && for f in pendientes prioridades estado; do [ "$(s "$T/u1/$f.md")" = "$(s "$T/original/$f.md")" ] || exit 1; done'
ok "comprobar: sin nada que arreglar" 'p comprobar --work "$W" >/dev/null'
ok "z4_prioridades: sin avisos" '[ -z "$(prio "$R/scripts/z4_prioridades.py")" ]'
ok "z4-pendientes buscar: lo encuentra en su fichero" 'bash "$T/pend-nuevo" buscar Zeguridad 2>/dev/null | grep -q "^pendientes-zeguridad.md:1: ## Zeguridad"'
ok "z4-pendientes buscar: mismo recuento que antes" '[ "$(bash "$T/pend-nuevo" buscar Zeguridad 2>/dev/null | head -1)" = "$antes_buscar" ]'
ok "z4-pendientes ver: sale el título del fichero nuevo" 'bash "$T/pend-nuevo" ver | grep -q "^pendientes-zeguridad.md:1:## Zeguridad"'
ok "z4-cerebro-aviso: los mismos avisos que antes, salvo el tamaño (se mide por fichero)" '[ "$(aviso "$T/aviso" | grep -v "^• Pendientes general")" = "$(grep -v "^• Pendientes general" <<< "$antes_aviso")" ]'
out=$(p partir --work "$W" --solo "Zeguridad" 2>&1); e=$?
ok "partir otra vez el mismo: no queda, se niega" '[ $e -ne 0 ]'

echo "== Otros escriben después del piloto"
bash "$T/pend-nuevo" apuntar "Prueba: apunte de Zentralita tras el piloto" >/dev/null
printf -- '- línea de otro chat en su tarea\n' >> "$W/.claude/pendientes-zeguridad.md"
esperado=$T/esperado; cp "$T/original/pendientes.md" "$esperado"; grep -h '^- 20.* Prueba: apunte' "$W/.claude/pendientes.md" >> "$esperado"
ok "apuntar va al buzón, en «Desde Telegram»" '[ "$(tail -1 "$W/.claude/pendientes.md" | grep -c "Prueba: apunte")" = 1 ] && [ "$(grep -c "^## Desde Telegram" "$W/.claude/pendientes.md")" = 2 ]'
python3 -I - "$esperado" <<'PY'
import sys, re
p = sys.argv[1]; t = open(p, encoding='utf-8').read()
i = t.index('## Zeguridad'); j = t.index('\n## ', i) + 1
open(p, 'w', encoding='utf-8').write(t[:j] + '- línea de otro chat en su tarea\n' + t[j:])
PY

echo "== El resto, con el buzón nuevo"
out=$(p partir --work "$W" --nombres "$NOMBRES" --buzon 2>&1); e=$?; echo "$out" | grep -v '^movido' | sed 's/^/   /'
ok "partir sale bien y mueve todos menos los de Telegram" '[ $e = 0 ] && [ "$(ls "$W/.claude"/pendientes-*.md | wc -l)" = "$(( $(grep -c "^## " "$T/original/pendientes.md") - 2 ))" ]'
ok "el buzón: la entrada nueva con la marca y solo los dos «Desde Telegram»" 'grep -q "<!-- z4: buzón -->" "$W/.claude/pendientes.md" && [ "$(grep "^## " "$W/.claude/pendientes.md" | grep -vc "^## Desde Telegram")" = 0 ]'
ok "unir: el original más lo escrito después, en su sitio" 'p unir --work "$W" --a "$T/u2" >/dev/null && [ "$(s "$T/u2/pendientes.md")" = "$(s "$esperado")" ] && [ "$(s "$T/u2/prioridades.md")" = "$(s "$T/original/prioridades.md")" ] && [ "$(s "$T/u2/estado.md")" = "$(s "$T/original/estado.md")" ]'
ok "nada se pierde: las líneas del original (más lo de después) están todas, en el buzón, en los ficheros o en la entrada guardada" 'python3 -I - "$W/.claude" "$esperado" <<"PY"
import sys, glob, collections
cl, esp = sys.argv[1], sys.argv[2]
hay = collections.Counter()
for f in [cl + "/pendientes.md", cl + "/orden-pendientes.md"] + glob.glob(cl + "/pendientes-*.md"):
    hay.update(open(f, encoding="utf-8").read().splitlines())
falta = collections.Counter(open(esp, encoding="utf-8").read().splitlines()) - hay
sys.exit(1 if falta else 0)
PY'
ok "comprobar tras partirlo todo: dice qué falta (punteros a mano) y no rompe" 'p comprobar --work "$W" > "$T/comp"; tail -1 "$T/comp" | grep -q "ficheros por tarea"'
echo "   comprobar: $(tail -1 "$T/comp")"; grep '^MAL' "$T/comp" | sed 's/^/   /' | head -40
ok "z4_prioridades: nada en el buzón fuera de Telegram" '! prio "$R/scripts/z4_prioridades.py" | grep -q "bloque en el buzón"'
ok "z4-cerebro-aviso: los mismos avisos, salvo el tamaño y el apunte de Telegram de la prueba" '[ "$(aviso "$T/aviso" | grep -v "^• Pendientes general\|de Telegram sin ordenar")" = "$(grep -v "^• Pendientes general\|de Telegram sin ordenar" <<< "$antes_aviso")" ]'
tg(){ grep -o "^• [0-9]* apuntes\? de Telegram" | awk '{n+=$2} END {print n+0}'; }
ok "z4-cerebro-aviso: el umbral por fichero (avisa del mayor, con su nombre, y no del buzón)" 'aviso "$T/aviso" | grep -q "^• Pendientes general, pendientes-acceso-de-claude-a-todos-los-servidores-y.md: " && ! aviso "$T/aviso" | grep -q "^• Pendientes general: "'
ok "z4-cerebro-aviso: cuenta el apunte nuevo de Telegram" '[ "$(aviso "$T/aviso" | tg)" = "$(( $(tg <<< "$antes_aviso") + 1 ))" ]'
ok "z4-pendientes buscar: mismo recuento que con el original (y lo de después)" '[ "$(bash "$T/pend-nuevo" buscar "Cloud 1" 2>/dev/null | head -1 | grep -o "^Coincidencias: [0-9]*")" = "Coincidencias: $(grep -ci "cloud 1" "$esperado")" ]'
bash "$T/pend-nuevo" apuntar "Prueba: apunte con el buzón nuevo" >/dev/null
ok "apuntar con el buzón nuevo: al final y sin abrir otro apartado" 'tail -1 "$W/.claude/pendientes.md" | grep -q "Prueba: apunte con el buzón nuevo" && [ "$(grep -c "^## Desde Telegram" "$W/.claude/pendientes.md")" = 2 ]'
printf '## Tarea nueva de otro chat\n- algo\n' > "$W/.claude/pendientes-tarea-nueva.md"
ok "z4_prioridades: avisa de un fichero sin nombrar en el índice" 'prio "$R/scripts/z4_prioridades.py" | grep -q "pendientes-tarea-nueva.md → «fichero sin nombrar"'
sed -i 's/pendientes-zeguridad.md → «/pendientes-zeguridad-mal.md → «/' "$W/.claude/prioridades.md"
ok "z4_prioridades: avisa de un fichero nombrado que no existe" 'prio "$R/scripts/z4_prioridades.py" | grep -q "nombra .claude/pendientes-zeguridad-mal.md, que no existe"'
sed -i 's/pendientes-zeguridad-mal.md → «/pendientes-zeguridad.md → «/' "$W/.claude/prioridades.md"
printf '\n## Bloque suelto en el buzón\n- x\n' >> "$W/.claude/pendientes.md"
ok "z4_prioridades: avisa de un bloque suelto en el buzón" 'prio "$R/scripts/z4_prioridades.py" | grep -q "bloque en el buzón.*Bloque suelto"'
ok "z4-cerebro-aviso: lee el fichero nuevo (su bloque cuenta)" 'HOME=$H python3 -I "$T/aviso" --simula >/dev/null'
ok "unir con un fichero nuevo y un bloque suelto: van al final, nada se pierde" 'p unir --work "$W" --a "$T/u3" >/dev/null && grep -q "^## Tarea nueva de otro chat" "$T/u3/pendientes.md" && grep -q "^## Bloque suelto en el buzón" "$T/u3/pendientes.md" && grep -q "Prueba: apunte con el buzón nuevo" "$T/u3/pendientes.md"'

echo "== Casos malos"
C=$T/c; mkdir -p "$C/.claude"; cp "$T/original"/*.md "$C/.claude/"
sha0=$(cat "$C/.claude"/*.md | sha256sum)
out=$(p partir --work "$C" --solo "Zentralita:" 2>&1); e=$?
ok "--solo que vale para dos bloques: se niega" '[ $e -ne 0 ] && grep -q "vale para 2" <<< "$out"'
out=$(p partir --work "$C" --solo "Desde Telegram" 2>&1); e=$?
ok "--solo de «Desde Telegram»: se niega" '[ $e -ne 0 ]'
out=$(p partir --work "$C" --buzon 2>&1); e=$?
ok "sin nombres a mano, con nombres repetidos: se niega y dice cuáles" '[ $e -ne 0 ] && grep -q "repetidos.*pendientes-zentralita.md" <<< "$out"'
chmod a-w "$C/.claude/prioridades.md"
out=$(p partir --work "$C" --nombres "$NOMBRES" --solo "Zeguridad" 2>&1); e=$?
chmod u+w "$C/.claude/prioridades.md"
ok "si falla a mitad (prioridades.md sin permiso): lo devuelve todo como estaba" '[ $e -ne 0 ] && grep -q "como estaba" <<< "$out" && [ "$(cat "$C/.claude"/*.md | sha256sum)" = "$sha0" ] && ! ls "$C/.claude"/pendientes-*.md >/dev/null 2>&1 && [ ! -e "$C/.claude/orden-pendientes.md" ]'
out=$(python3 -I - "$PARTIR" "$C/.claude" <<'PY' 2>&1
import sys, importlib.util
from pathlib import Path
sp = importlib.util.spec_from_file_location('partir', sys.argv[1]); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
cl = Path(sys.argv[2]); viejo = m.planea
def planea(*a):
    r = viejo(*a)
    with open(cl / 'estado.md', 'a', encoding='utf-8') as f: f.write('- línea de otro chat mientras parto\n')
    return r
m.planea = planea
try: m.partir(cl, m.nombres_a_mano(None), ['Zeguridad'], False)
except SystemExit as e: print('salida', e.code)
PY
)
ok "si otro chat escribe mientras planea: se para (salida 3) sin escribir nada" 'grep -q "salida 3" <<< "$out" && ! ls "$C/.claude"/pendientes-*.md >/dev/null 2>&1 && [ ! -e "$C/.claude/orden-pendientes.md" ] && [ "$(s "$C/.claude/pendientes.md")" = "$(s "$T/original/pendientes.md")" ]'
cp "$T/original/estado.md" "$C/.claude/"
flock "$C/.claude/pendientes.md" sleep 2 & sleep 0.3; t0=$SECONDS
p partir --work "$C" --solo "Zeguridad" >/dev/null 2>&1; e=$?; wait
ok "espera su turno si z4-pendientes apuntar tiene el cerrojo" '[ $e = 0 ] && [ $((SECONDS-t0)) -ge 1 ]'
g=$T/guardado; p unir --work "$C" --en-sitio --guardar "$g" >/dev/null; e=$?
ok "unir en sitio: vuelve al original y guarda lo de antes" '[ $e = 0 ] && for f in pendientes prioridades estado; do [ "$(s "$C/.claude/$f.md")" = "$(s "$T/original/$f.md")" ] || exit 1; done && ! ls "$C/.claude"/pendientes-*.md >/dev/null 2>&1 && [ -f "$g/pendientes-zeguridad.md" ] && [ -f "$g/orden-pendientes.md" ]'
ok "unir sin --a ni --en-sitio: se niega" '! p unir --work "$C" >/dev/null 2>&1'

echo "== Resultado: $mal mal"
[ "$mal" = 0 ]
