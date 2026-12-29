#!/usr/bin/env bash
# Pruebas de sync.sh --trozos con un HOME falso y un remoto local: no toca nada real. Uso: scripts/z4_trozos_prueba.sh
set -uo pipefail
O=$(cd "$(dirname "$0")/.." && pwd); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; export HOME=$T/home
export GIT_CONFIG_GLOBAL=$T/gc; mkdir -p "$HOME/.claude/skills/z4-a" "$HOME/w/.claude" 
git config --global user.name p; git config --global user.email p@p; git config --global init.defaultBranch main
git init -q --bare "$T/remoto.git"; git clone -q "$T/remoto.git" "$HOME/claude-config" 2>/dev/null
C=$HOME/claude-config; cd "$C" || exit 1
mkdir -p scripts srv global; cp "$O/sync.sh" .; cp "$O/scripts/z4_trozos.py" "$O/scripts/z4_fechas.py" "$O/scripts/z4_proyectos.py" scripts/
echo srv > .servidor; echo .servidor > .gitignore; echo "w $HOME/w" > srv/proyectos.txt
seq -f 'regla %g' 30 > "$HOME/.claude/CLAUDE.md"; echo '{}' > "$HOME/.claude/settings.json"; echo skill > "$HOME/.claude/skills/z4-a/SKILL.md"
echo pro > "$HOME/w/CLAUDE.md"; seq -f 'pendiente %g' 30 > "$HOME/w/.claude/pendientes.md"
cp "$HOME/.claude/CLAUDE.md" "$HOME/.claude/settings.json" global/
git add -A; git commit -qm base; git push -q origin main
h=$(./sync.sh | sed -n 's/^Huella: //p'); ./sync.sh --si inicio --huella "$h" | tail -1
ok(){ if eval "$2"; then echo "BIEN  $1"; else echo "MAL   $1"; fi; }
hash(){ ./sync.sh --trozos | awk -v p="$1" '/^== Trozo/{h=$3} index($0,p){print h; exit}'; }
rem(){ git show "origin/main:$1"; }
P=$HOME/w/.claude/pendientes.md; G=$HOME/.claude/CLAUDE.md

sed -i '5a MIO uno' "$P"; sed -i '20a AJENO uno' "$P"; sed -i '10s/$/ MIA/' "$G"; sed -i '25s/$/ AJENA/' "$G"
a=$(hash 'MIO uno'); b=$(hash ' MIA'); sed -i '1i AJENO dos' "$P"; antes=$(cat "$P" "$G" | md5sum)
ok "el hash no cambia si otra sesión escribe en otro sitio" '[ "$a" = "$(hash "MIO uno")" ]'
out=$(./sync.sh --si "docs: lo mio" --trozos "$a,$b" 2>&1); echo "$out"
ok "sube lo mío" 'rem srv/w/claude/pendientes.md | grep -q "MIO uno" && rem global/CLAUDE.md | grep -q " MIA"'
ok "no sube lo ajeno" '! git grep -q AJEN origin/main'
ok "no toca los ficheros del servidor" '[ "$antes" = "$(cat "$P" "$G" | md5sum)" ]'
ok "repo limpio y al día" '[ -z "$(git status --porcelain)" ] && [ "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)" ]'
ok "la prueba en seco antigua sigue y solo ve lo ajeno" './sync.sh > "$T/o" 2>&1; grep -q "^+AJENO dos" "$T/o" && ! grep -q "^+MIO" "$T/o"'

c=$(hash 'AJENO uno'); sed -i 's/AJENO uno/AJENO uno bis/' "$P"; r0=$(git rev-parse origin/main)
out=$(./sync.sh --si x --trozos "$c" 2>&1); e=$?
ok "si el trozo cambió tras enseñarlo, se niega" '[ $e -ne 0 ] && [ "$r0" = "$(git rev-parse origin/main)" ] && grep -q "Nada\|No se ha subido nada" <<<"$out"'

echo cod1 > scripts/uno.sh; git add scripts/uno.sh; git commit -qm "feat: codigo ajeno"; echo cod2 > scripts/dos.sh; git add scripts/dos.sh; git commit -qm "feat: codigo mio"; echo medias > scripts/medias.sh
cm=$(git rev-parse --short HEAD); sed -i '15a MIO tres' "$P"; d=$(hash 'MIO tres')
./sync.sh --si "docs: con commit" --trozos "$d" --commits "$cm" 2>&1 | tail -2
ok "sube mi commit y mi trozo, no el commit ajeno" 'rem scripts/dos.sh >/dev/null && ! rem scripts/uno.sh 2>/dev/null && rem srv/w/claude/pendientes.md | grep -q "MIO tres"'
ok "el commit ajeno y el fichero a medias siguen" 'git log origin/main..HEAD --format=%s | grep -q "codigo ajeno" && [ -f scripts/medias.sh ]'
./sync.sh > "$T/o" 2>&1; e=$?
ok "después, sync.sh normal hace pull sin conflicto y no duplica" '[ $e = 0 ] && [ "$(git log origin/main..HEAD --format=%s)" = "feat: codigo ajeno" ]'

# carrera: otra sesión sube entre la lectura y el push
git clone -q "$T/remoto.git" "$T/otro"; sed -i '28a MIO carrera' "$P"; f=$(hash 'MIO carrera')
cat > "$C/.git/hooks/pre-push" <<H
#!/bin/sh
[ -f "$T/ya" ] && exit 0
touch "$T/ya"; cd "$T/otro" && env -u GIT_DIR sh -c 'echo z > scripts/z.sh; git add scripts/z.sh; git commit -qm otra; git push -q origin main'
H
chmod +x "$C/.git/hooks/pre-push"; ./sync.sh --si "docs: carrera" --trozos "$f" 2>&1 | tail -1; rm "$C/.git/hooks/pre-push"
ok "carrera: se rehace encima de la otra subida" 'rem scripts/z.sh >/dev/null && rem srv/w/claude/pendientes.md | grep -q "MIO carrera"'

# otro servidor cambia el global
cd "$T/otro" || exit 1; git pull -q; sed -i '2s/$/ REMOTA/' global/CLAUDE.md; git commit -qam remoto; git push -q origin main; cd "$C" || exit 1
ok "global cambiado en otro servidor: avisa y no ofrece trozos del global" './sync.sh --trozos > "$T/o"; grep -q "Aviso: global/CLAUDE.md" "$T/o" && ! grep -q "Trozo.*global/CLAUDE.md" "$T/o"'
# skill nueva, fichero borrado, sin salto final, carpeta vacía
mkdir -p "$HOME/.claude/skills/z4-b"; printf 'sin salto' > "$HOME/.claude/skills/z4-b/SKILL.md"; g=$(hash 'sin salto')
rm "$HOME/.claude/skills/z4-a/SKILL.md"; k=$(./sync.sh --trozos | awk '/z4-a/{print $3}')
./sync.sh --si "chore: skills" --trozos "$g,$k" 2>&1 | tail -1
ok "fichero nuevo sin salto final y fichero borrado" '[ "$(rem global/skills/z4-b/SKILL.md)" = "sin salto" ] && ! rem global/skills/z4-a/SKILL.md 2>/dev/null'
mv "$P" "$T/p"; ok "carpeta vacía: avisa y no propone borrar" './sync.sh --trozos > "$T/o"; grep -q "está vacía" "$T/o" && ! grep -q "Trozo.*pendientes" "$T/o"'; mv "$T/p" "$P"
r0=$(git ls-remote "$T/remoto.git" main); ./sync.sh --si x --trozos zzz >/dev/null 2>&1; ./sync.sh --si --trozos "$f" >/dev/null 2>&1; ./sync.sh --trozos "$f" >/dev/null 2>&1
ok "hash inventado, sin mensaje o sin --si: no sube" '[ "$r0" = "$(git ls-remote "$T/remoto.git" main)" ]'
# --pendientes (Carlos, 18-dic-2026): solo trozos de un claude/pendientes.md de proyecto, sin --commits
sed -i '3a MIO pend' "$P"; echo 'MIO hecho' > "$HOME/w/.claude/hechos.md"; printf '\nMIA skill\n' >> "$HOME/.claude/skills/z4-b/SKILL.md"
p1=$(hash 'MIO pend'); h1=$(hash 'MIO hecho'); s1=$(hash 'MIA skill'); r0=$(git ls-remote "$T/remoto.git" main)
ok "hay trozos de pendientes, hechos y skill" '[ -n "$p1" ] && [ -n "$h1" ] && [ -n "$s1" ]'
out=$(./sync.sh --pendientes "docs: hechos" --trozos "$h1" 2>&1); e=$?
ok "--pendientes rechaza un trozo de hechos.md" '[ $e -ne 0 ] && grep -q "no lo son: srv/w/claude/hechos.md" <<<"$out" && [ "$r0" = "$(git ls-remote "$T/remoto.git" main)" ]'
./sync.sh --pendientes "docs: skill" --trozos "$s1" >/dev/null 2>&1; e=$?
ok "--pendientes rechaza un trozo de una skill" '[ $e -ne 0 ] && [ "$r0" = "$(git ls-remote "$T/remoto.git" main)" ]'
./sync.sh --pendientes "docs: mezcla" --trozos "$p1,$h1" >/dev/null 2>&1; e=$?
ok "--pendientes rechaza la mezcla y no sube ni lo de pendientes" '[ $e -ne 0 ] && [ "$r0" = "$(git ls-remote "$T/remoto.git" main)" ]'
echo cod3 > scripts/tres.sh; git add scripts/tres.sh; git commit -qm "feat: tres"; c3=$(git rev-parse --short HEAD)
./sync.sh --pendientes "docs: con commit" --trozos "$p1" --commits "$c3" >/dev/null 2>&1; e1=$?
./sync.sh --si "docs: x" --pendientes "docs: y" --trozos "$p1" >/dev/null 2>&1; e2=$?
./sync.sh --pendientes "docs: sin trozos" >/dev/null 2>&1; e3=$?
ok "--pendientes con --commits, con --si o sin --trozos: no sube" '[ $e1 -ne 0 ] && [ $e2 -ne 0 ] && [ $e3 -ne 0 ] && [ "$r0" = "$(git ls-remote "$T/remoto.git" main)" ]'
./sync.sh --pendientes "docs: pendientes" --trozos "$p1" 2>&1 | tail -1
ok "--pendientes sube un trozo de pendientes y nada más" 'rem srv/w/claude/pendientes.md | grep -q "MIO pend" && ! rem srv/w/claude/hechos.md 2>/dev/null && ! rem global/skills/z4-b/SKILL.md | grep -q "MIA skill" && ! rem scripts/tres.sh 2>/dev/null'
# Un fichero por tarea (29-dic-2026): --pendientes vale para pendientes-<nombre>.md, no para otros nombres ni para borrar
printf '## Tarea x\nMIO tarea x\n' > "$HOME/w/.claude/pendientes-tarea-x.md"; printf 'MIO raro\n' > "$HOME/w/.claude/pendientes-Raro.md"
px=$(hash 'MIO tarea x'); pr=$(hash 'MIO raro'); r0=$(git ls-remote "$T/remoto.git" main)
./sync.sh --pendientes "docs: raro" --trozos "$pr" >/dev/null 2>&1; e=$?
ok "--pendientes rechaza un nombre que no es pendientes-<minúsculas y guiones>.md" '[ $e -ne 0 ] && [ "$r0" = "$(git ls-remote "$T/remoto.git" main)" ]'
rm "$HOME/w/.claude/pendientes-Raro.md"
./sync.sh --pendientes "docs: tarea x" --trozos "$px" 2>&1 | tail -1
ok "--pendientes sube un fichero nuevo de tarea" 'rem srv/w/claude/pendientes-tarea-x.md | grep -q "MIO tarea x"'
rm "$HOME/w/.claude/pendientes-tarea-x.md"; pb=$(hash 'MIO tarea x'); r0=$(git ls-remote "$T/remoto.git" main)
out=$(./sync.sh --pendientes "docs: borra" --trozos "$pb" 2>&1); e=$?
ok "--pendientes no sube el borrado de un fichero de tarea" '[ $e -ne 0 ] && grep -q "no sube el borrado" <<<"$out" && [ "$r0" = "$(git ls-remote "$T/remoto.git" main)" ]'
./sync.sh --si "chore: borra tarea x" --trozos "$pb" >/dev/null 2>&1
ok "con --si (OK de Carlos), el borrado sí sube" '! rem srv/w/claude/pendientes-tarea-x.md >/dev/null 2>&1'
# --trozos h:N en un trozo que también cambia líneas (Carlos, 18-dic-2026, opción B): emparejar por parecido
sed -i 's/^pendiente 12$/pendiente 12 AJENA cambiada/' "$P"; sed -i '/^pendiente 12 AJENA cambiada$/a MIO pegado' "$P"
t1=$(hash 'MIO pegado'); ./sync.sh --trozos | grep -q '(para :N: sustituyen a una «-» +1↔-1; nuevas +2)'; e=$?
ok "la lista enseña cómo se emparejan las líneas" '[ $e = 0 ]'
./sync.sh --si "docs: pegado" --trozos "$t1:2" 2>&1 | tail -1
ok "replace: sube mi línea pegada a la que cambió otra sesión, y deja la vieja" 'rem srv/w/claude/pendientes.md | grep -qx "MIO pegado" && rem srv/w/claude/pendientes.md | grep -qx "pendiente 12"'
sed -i 's/^pendiente 18$/pendiente 18 MIA/' "$P"; sed -i '/^pendiente 18 MIA$/a AJENO tres\nAJENO cuatro' "$P"
t2=$(hash 'pendiente 18 MIA'); ./sync.sh --si "docs: cambiada" --trozos "$t2:1" 2>&1 | tail -1
ok "replace: sube mi línea cambiada sin las que otras sesiones pegaron detrás" 'rem srv/w/claude/pendientes.md | grep -qx "pendiente 18 MIA" && ! rem srv/w/claude/pendientes.md | grep -qx "pendiente 18"'
sed -i 's/^pendiente 22$/MIO reescrita del todo/' "$P"; t3=$(hash 'MIO reescrita'); r0=$(git ls-remote "$T/remoto.git" main)
out=$(./sync.sh --si x --trozos "$t3:1" 2>&1); e=$?
ok "replace con una «+» y una «-» sin pareja: se niega" '[ $e -ne 0 ] && grep -q "no se parece" <<<"$out" && [ "$r0" = "$(git ls-remote "$T/remoto.git" main)" ]'
# aviso de hora futura (Carlos, 18-dic-2026): solo detrás de la fecha de hoy (de 23:50 a 23:59 la primera falla: 23:5x ya no es futura)
hoy=$(TZ=Europe/Madrid date +%-d)-$(TZ=Europe/Madrid date +%m | sed 's/^01$/ene/;s/^02$/feb/;s/^03$/mar/;s/^04$/abr/;s/^05$/may/;s/^06$/jun/;s/^07$/jul/;s/^08$/ago/;s/^09$/sep/;s/^10$/oct/;s/^11$/nov/;s/^12$/dic/')
sed -i "26a MIO hora ($hoy, 23:5x)" "$P"; sed -i "27a MIO hora vieja (1-ene-2020, 23:59)" "$P"
./sync.sh --trozos > "$T/o"
ok "avisa de una hora futura de hoy y no de la de otro día" 'grep -q "^  23:5x: .*MIO hora" "$T/o" && ! grep -q "^  23:59: .*vieja" "$T/o"'
ok "z4_fechas: hora futura de hoy, no la pasada, ni la de otra fecha, ni sin fecha" 'python3 -I -c "
import sys, datetime as d; sys.path.insert(0, \"scripts\"); import z4_fechas as f
t = \"(18-dic-2026, 22:0x) a\\n(18-dic, 21:4x) b\\n(17-dic, 23:00; 18-dic, 10:00) c\\n22:30 d\\n2026-12-18T23:44:25 e\"
r = f.horas_futuras(t, d.datetime(2026, 12, 18, 21, 46)); sys.exit(0 if [x[1] for x in r] == [\"22:0x\"] else 1)"'
ok "lo ajeno nunca ha salido" '! git grep -q AJEN origin/main'
# --pendientes se para con una hora de hoy posterior a ahora (19-dic-2026: «04:1x» escrito a las 03:53 subió sin aviso)
t4=$(hash 'MIO hora ('); r0=$(git ls-remote "$T/remoto.git" main)
out=$(./sync.sh --pendientes "docs: hora" --trozos "$t4" 2>&1); e=$?
ok "--pendientes se para con una hora futura de hoy" '[ $e -ne 0 ] && grep -q "hora de hoy posterior" <<<"$out" && [ "$r0" = "$(git ls-remote "$T/remoto.git" main)" ]'
out=$(./sync.sh --pendientes "docs: hora" --hora-futura-ok --trozos "$t4" 2>&1); e=$?
ok "--hora-futura-ok la deja subir" '[ $e -eq 0 ] && rem srv/w/claude/pendientes.md | grep -q "MIO hora ("'
ok "z4_fechas: «04:1x:» con dos puntos detrás sí cuenta; «22:00:15», no" 'python3 -I -c "
import sys, datetime as d; sys.path.insert(0, \"scripts\"); import z4_fechas as f
t = \"**19-dic, 04:1x:** a\\n19-dic 22:00:15 b\"
r = f.horas_futuras(t, d.datetime(2026, 12, 19, 3, 53)); sys.exit(0 if [x[1] for x in r] == [\"04:1x\"] else 1)"'
# Servidor nuevo: con «* <base>» en proyectos.txt, su carpeta se respalda sola si tiene cerebro (Carlos, 20-dic-2026)
echo "* $HOME/w" >> srv/proyectos.txt; mkdir -p "$HOME/w/nuevo-srv" "$HOME/w/trabajo"
echo "cerebro del nuevo" > "$HOME/w/nuevo-srv/CLAUDE.md"; echo salida > "$HOME/w/trabajo/salida.txt"
hn=$(hash 'cerebro del nuevo')
ok "servidor nuevo: sale solo en --trozos" '[ -n "$hn" ]'
./sync.sh --si "docs: servidor nuevo" --trozos "$hn" >/dev/null 2>&1
ok "servidor nuevo: se sube" 'rem srv/nuevo-srv/CLAUDE.md | grep -q "cerebro del nuevo"'
ok "carpeta de trabajo sin cerebro: no entra" '! ./sync.sh --trozos 2>&1 | grep -q "srv/trabajo"'

# Estilos de salida (28-dic-2026), en un entorno limpio: se respaldan los z4-*, por trozos y con la subida completa,
# y se restauran si faltan.
export HOME=$T/home2; E=$HOME/.claude/output-styles; mkdir -p "$E" "$HOME/.claude/skills/z4-a" "$HOME/w"
git init -q --bare "$T/remoto2.git"; git clone -q "$T/remoto2.git" "$HOME/claude-config" 2>/dev/null
cd "$HOME/claude-config" || exit 1; mkdir -p scripts srv global
cp "$O/sync.sh" .; cp "$O"/scripts/z4_trozos.py "$O"/scripts/z4_fechas.py "$O"/scripts/z4_proyectos.py "$O"/scripts/z4_prioridades.py scripts/
echo srv > .servidor; printf '.servidor\n__pycache__/\n' > .gitignore; echo "w $HOME/w" > srv/proyectos.txt
echo regla > "$HOME/.claude/CLAUDE.md"; echo '{}' > "$HOME/.claude/settings.json"; echo skill > "$HOME/.claude/skills/z4-a/SKILL.md"; echo pro > "$HOME/w/CLAUDE.md"
cp "$HOME/.claude/CLAUDE.md" "$HOME/.claude/settings.json" global/; git add -A; git commit -qm base; git push -q origin main
completa(){ local h; h=$(./sync.sh 2>/dev/null | sed -n 's/^Huella: //p'); ./sync.sh --si "$1" --huella "$h" 2>&1; git fetch -q; }
completa inicio > /dev/null
echo 'ESTILO uno' > "$E/z4-formato.md"; echo 'ajeno' > "$E/otro.md"
./sync.sh --si "feat: estilo" --trozos "$(hash 'ESTILO uno')" > /dev/null 2>&1; git fetch -q
ok "estilo nuevo: se sube por trozos" 'rem global/output-styles/z4-formato.md | grep -q "ESTILO uno"'
echo 'ESTILO dos' >> "$E/z4-formato.md"; out=$(completa "docs: estilo")
ok "estilo cambiado: entra en la subida completa" 'grep -q "Hecho y subido" <<< "$out" && rem global/output-styles/z4-formato.md | grep -q "ESTILO dos"'
ok "un estilo que no es z4-* no se sube" '! rem global/output-styles/otro.md > /dev/null 2>&1'
rm "$E/z4-formato.md"
ok "estilo que falta aquí: el modo prueba propone restaurarlo" 'grep -q "Cambia en el servidor: $E/z4-formato.md" <<< "$(./sync.sh 2>/dev/null)"'
# Restaurar de verdad (29-dic-2026): la huella no puede depender de la carpeta temporal ni de la hora.
h1=$(./sync.sh 2>/dev/null | sed -n 's/^Huella: //p'); sleep 1; h2=$(./sync.sh 2>/dev/null | sed -n 's/^Huella: //p')
ok "restaurar: la huella es la misma en dos ejecuciones seguidas" '[ -n "$h1" ] && [ "$h1" = "$h2" ]'
echo 'regla nueva' >> "$HOME/.claude/CLAUDE.md"; out=$(./sync.sh --si "docs: x" --huella "$h1" 2>&1)
ok "restaurar: si algo cambia después del modo prueba, se para y no toca nada" 'grep -q "^ALTO" <<< "$out" && [ ! -e "$E/z4-formato.md" ]'
out=$(completa "docs: restaura")
ok "restaurar: el estilo que faltaba vuelve igual que en el repo" 'grep -q "Hecho y subido\|sin cambios" <<< "$out" && rem global/output-styles/z4-formato.md | cmp -s - "$E/z4-formato.md"'

# La rama local no se separa de GitHub (29-dic-2026): lo que se sube rehecho sustituye al commit local.
lr(){ git rev-list --left-right --count HEAD...origin/main | tr '\t' ' '; }
completa "docs: al día" > /dev/null
echo uno > scripts/a.txt; git add scripts/a.txt; git commit -qm "feat: a"; ca=$(git rev-parse --short HEAD)
echo dos > scripts/b.txt; git add scripts/b.txt; git commit -qm "feat: b"
echo 'MIO rama' >> "$HOME/w/CLAUDE.md"
out=$(./sync.sh --si "docs: con commit" --trozos "$(hash 'MIO rama')" --commits "$ca" 2>&1)
ok "rama: tras subir un commit y un trozo, solo queda delante el commit sin subir" '[ "$(lr)" = "1 0" ] && [ "$(git log -1 --format=%s)" = "feat: b" ]'
ok "rama: los ficheros siguen y el repo está limpio" '[ "$(cat scripts/a.txt scripts/b.txt | tr "\n" " ")" = "uno dos " ] && [ -z "$(git status --porcelain)" ]'
ok "rama: sin aviso, y «Hecho y subido» sigue siendo la última línea" '! grep -q "RAMA SEPARADA" <<< "$out" && tail -1 <<< "$out" | grep -q "^Hecho y subido"'
./sync.sh --si "feat: b" --commits "$(git rev-parse --short HEAD)" > /dev/null 2>&1
ok "rama: subido todo, idéntica a GitHub" '[ "$(lr)" = "0 0" ]'
otro(){ rm -rf "$T/otro"; git clone -q "$T/remoto2.git" "$T/otro"; (cd "$T/otro" && echo "$2" > "$1" && git add "$1" && git commit -qm "otro servidor" && git push -q); }
otro scripts/a.txt "remoto"; echo "sin commit de otra sesión" > scripts/a.txt; echo 'MIO dos' >> "$HOME/w/CLAUDE.md"
out=$(./sync.sh --si "docs: x" --trozos "$(hash 'MIO dos')" 2>&1)
ok "rama: no pisa un cambio sin commit de otra sesión, y avisa" 'grep -q "RAMA SEPARADA" <<< "$out" && [ "$(cat scripts/a.txt)" = "sin commit de otra sesión" ] && grep -q "^Hecho y subido" <<< "$out"'
git checkout -q -- scripts/a.txt; otro scripts/nuevo.txt "remoto"; echo "sin seguimiento" > scripts/nuevo.txt; echo 'MIO tres' >> "$HOME/w/CLAUDE.md"
out=$(./sync.sh --si "docs: x" --trozos "$(hash 'MIO tres')" 2>&1)
ok "rama: tampoco pisa un fichero sin seguimiento" '[ "$(cat scripts/nuevo.txt)" = "sin seguimiento" ] && grep -q "RAMA SEPARADA" <<< "$out"'
rm scripts/nuevo.txt; echo 'MIO cuatro' >> "$HOME/w/CLAUDE.md"; ./sync.sh --si "docs: x" --trozos "$(hash 'MIO cuatro')" > /dev/null 2>&1
ok "rama: quitado el estorbo, la siguiente subida la pone al día" '[ "$(lr)" = "0 0" ] && [ "$(cat scripts/nuevo.txt)" = remoto ]'
echo choca > scripts/a.txt; git commit -qm "fix: choca" -- scripts/a.txt; otro scripts/a.txt "remoto 2"; echo 'MIO cinco' >> "$HOME/w/CLAUDE.md"; h0=$(git rev-parse HEAD)
out=$(./sync.sh --si "docs: x" --trozos "$(hash 'MIO cinco')" 2>&1)
ok "rama: si un commit sin subir choca, no se mueve y avisa" 'grep -q "RAMA SEPARADA.*" <<< "$out" && grep -q choca <<< "$out" && [ "$(git rev-parse HEAD)" = "$h0" ]'
git reset -q --hard origin/main

# sync.sh completo: un proyecto sin CLAUDE.md no lo rompe, y si se corta no deja nada a medias.
mkdir -p "$HOME/f/.claude"; echo "FICHA uno" > "$HOME/f/.claude/web.md"; echo "f $HOME/f" >> srv/proyectos.txt; git commit -qm "chore: f" -- srv/proyectos.txt
out=$(completa "docs: ficha")
ok "completo: un proyecto sin CLAUDE.md se sube" 'grep -q "Hecho y subido" <<< "$out" && rem srv/f/claude/web.md | grep -q "FICHA uno"'
echo "FICHA dos" >> "$HOME/f/.claude/web.md"; echo 'MIO seis' >> "$HOME/w/CLAUDE.md"
mkdir -p "$T/falso"; printf '#!/bin/sh\nexit 7\n' > "$T/falso/rsync"; chmod +x "$T/falso/rsync"
out=$(PATH=$T/falso:$PATH ./sync.sh 2>&1); e=$?
ok "completo: si algo falla a mitad, sale con error y el repo queda limpio" '[ "$e" = 7 ] && grep -q "cortado a mitad" <<< "$out" && [ -z "$(git status --porcelain)" ]'
printf '#!/bin/sh\nkill -TERM $PPID; sleep 1\n' > "$T/falso/rsync"; PATH=$T/falso:$PATH ./sync.sh > /dev/null 2>&1; sleep 1
ok "completo: si lo matan a mitad, el repo queda limpio" '[ -z "$(git status --porcelain)" ]'
./sync.sh 2>/dev/null | head -1 > /dev/null; sleep 1
ok "completo: cortado por un «| head», el repo queda limpio" '[ -z "$(git status --porcelain)" ]'
out=$(completa "docs: ficha dos")
ok "completo: después de todo eso, sigue subiendo" 'grep -q "Hecho y subido" <<< "$out" && rem srv/f/claude/web.md | grep -q "FICHA dos"'
flock .git/z4-al-dia.lock sleep 3 & sleep 0.3; t0=$SECONDS; h=$(./sync.sh 2>/dev/null | grep -c '^Huella'); wait
ok "completo: espera su turno si otra subida está moviendo la rama" '[ "$h" = 1 ] && [ $((SECONDS-t0)) -ge 2 ]'
for i in 1 2 3 4 5 6; do echo "MIO vez $i" >> "$HOME/w/CLAUDE.md"; ./sync.sh --si "docs: $i" --trozos "$(hash "MIO vez $i")" > "$T/t$i" 2>&1; done & 
bien=0; for i in 1 2 3 4 5 6; do ./sync.sh > "$T/c$i" 2>&1; grep -q '^Huella' "$T/c$i" && bien=$((bien+1)); done; wait
ok "completo y por trozos a la vez: los dos acaban bien" '[ "$bien" = 6 ] && [ "$(cat "$T"/t? | grep -c "^Hecho y subido")" = 6 ] && [ "$(lr)" = "0 0" ] && [ -z "$(git status --porcelain)" ]'
