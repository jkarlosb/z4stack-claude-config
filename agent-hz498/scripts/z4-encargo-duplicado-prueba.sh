#!/usr/bin/env bash
# Pruebas de z4-encargo-duplicado con un HOME falso: no toca nada real. Uso: z4-encargo-duplicado-prueba.sh [--reales]
# shellcheck disable=SC2034  # a, b y out se usan dentro del eval de ok()
# --reales: además, en seco con los .jsonl reales (solo lectura, enlazados) y los dos pares duplicados del 18-dic-2026.
set -uo pipefail
H=$(cd "$(dirname "$0")" && pwd)/z4-encargo-duplicado.py
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; export HOME=$T/home; unset Z4_TAREA
P=$HOME/.claude/projects/-home-agent-work; mkdir -p "$P"; A=$HOME/.cache/z4-encargo-duplicado/avisos
ok(){ if eval "$2"; then echo "BIEN  $1"; else echo "MAL   $1"; fi; }
M='Lee el Estado de ~/work/CLAUDE.md y el bloque «Autorizar a Claude por Telegram» y sigue con el plan'
msg(){ python3 -c 'import json,sys; print(json.dumps({"type":"user","timestamp":sys.argv[1],"cwd":"/home/agent/work","message":{"role":"user","content":sys.argv[2]}}))' "$1" "$2"; }
hook(){ python3 -c 'import json,sys; print(json.dumps({"session_id":"cse_x","transcript_path":sys.argv[1],"prompt":sys.argv[2],"hook_event_name":"UserPromptSubmit"}))' "$1" "$2" | python3 -I "$H"; }

msg 2026-12-18T20:13:11Z "$M" > "$P/aaaa.jsonl"
out=$(hook "$P/bbbb.jsonl" "$M")
ok "la sesión nueva con el mismo primer mensaje recibe el aviso con el id de la otra" 'grep -q "id local aaaa" <<<"$out" && grep -q "18-dic a las 21:13" <<<"$out"'
ok "deja el aviso para la otra" '[ -f "$A/aaaa" ] && grep -q "id local bbbb" "$A/aaaa"'
msg 2026-12-18T20:21:15Z "  $M " > "$P/bbbb.jsonl"
out=$(hook "$P/aaaa.jsonl" "OK al plan, sigue con el punto 2 y dime qué ves al terminar")
ok "la otra lo recibe con su siguiente mensaje" 'grep -q "id local bbbb" <<<"$out"'
ok "y se borra: solo se dice una vez" '[ ! -f "$A/aaaa" ] && [ -z "$(hook "$P/aaaa.jsonl" "OK al plan, sigue con el punto 3 y dime qué ves al terminar")" ]'
ok "el actual ya en el transcript (con otros espacios) cuenta como primer mensaje" 'hook "$P/bbbb.jsonl" "$M" | grep -q "id local aaaa"'
rm -f "$A"/*; msg 2026-12-18T20:30:00Z "otra cosa más larga que cuarenta caracteres, sin duda alguna" >> "$P/bbbb.jsonl"
ok "con un segundo mensaje ya no es el primero: nada" '[ -z "$(hook "$P/bbbb.jsonl" "$M")" ]'
ok "mensaje corto: nada" 'msg 2026-12-18T20:00:00Z sigue > "$P/cccc.jsonl"; [ -z "$(hook "$P/dddd.jsonl" sigue)" ]'
touch -d '13 hours ago' "$P/aaaa.jsonl" "$P/bbbb.jsonl"
ok "la otra lleva más de 12 h sin actividad: nada" '[ -z "$(hook "$P/eeee.jsonl" "$M")" ]'
touch "$P/aaaa.jsonl"
ok "en una tarea de Telegram (Z4_TAREA): nada" '[ -z "$(Z4_TAREA=x hook "$P/ffff.jsonl" "$M")" ]'
ok "en otra carpeta de proyecto también lo ve" 'mkdir -p "$HOME/.claude/projects/-home-agent-otro"; [ -n "$(hook "$HOME/.claude/projects/-home-agent-otro/gggg.jsonl" "$M")" ]'
ok "entrada rota: sale con 0 y sin decir nada" 'o=$(echo "no es json" | python3 -I "$H"); [ $? -eq 0 ] && [ -z "$o" ]'
ok "registro.log apunta los pares" 'grep -q "bbbb = aaaa" "$HOME/.cache/z4-encargo-duplicado/registro.log"'

if [ "${1:-}" = --reales ]; then
  R=/home/agent/.claude/projects; rm -rf "$HOME/.claude/projects" "$HOME/.cache"; mkdir -p "$HOME/.claude"
  ln -s "$R" "$HOME/.claude/projects"
  for par in "cd9d9408 55e05480" "f4c7e8d4 cfeaba85"; do
    set -- $par; f=$(ls "$R"/-home-agent-work/"$1"*.jsonl)
    # el primer mensaje entero (puede tener varias líneas): el primero de tipo texto del .jsonl
    p=$(python3 -c 'import json,sys
for l in open(sys.argv[1]):
    d=json.loads(l)
    if d.get("type")=="user" and isinstance((d.get("message") or {}).get("content"),str) and not d.get("isMeta"):
        print(d["message"]["content"]); break' "$f")
    t0=$(date +%s.%N); a=$1; b=$2; out=$(hook "$T/nueva-$a.jsonl" "$p"); t1=$(date +%s.%N)
    ok "real: un clon del primer mensaje de $1 ve a $1 y a $2 ($(printf '%.2f' "$(echo "$t1 - $t0" | bc)") s)" 'grep -q "$a" <<<"$out" && grep -q "$b" <<<"$out"'
  done
  ok "real: los avisos van al HOME falso, no al real" 'ls "$HOME/.cache/z4-encargo-duplicado/avisos/" | grep -q 55e05480 && [ ! -e /home/agent/.cache/z4-encargo-duplicado ]'
fi
