#!/bin/bash
# z4-titulo-id-prueba.sh — pruebas de z4-titulo-id.py sin instalarlo (Carlos, 21-dic-2026). Uso: bash z4-titulo-id-prueba.sh [ruta del hook]
set -u
H=${1:-$(dirname "$0")/z4-titulo-id.py}
ID=89990c12-1a1a-4ded-abb9-d52fc586d98d; mal=0; n=0
p() { # nombre | esperado (vacío = no dice nada) | entorno | json
  local s; n=$((n+1))
  s=$(printf '%s' "$4" | env -i CLAUDE_CODE_SESSION_ID=$ID $3 /usr/bin/python3 -I "$H"); local rc=$?
  if [ $rc -eq 0 ] && { [ -z "$2" ] && [ -z "$s" ] || { [ -n "$2" ] && [[ "$s" == *"$2"* ]]; }; }; then echo "bien  $1"
  else echo "MAL   $1 (rc $rc): $s"; mal=$((mal+1)); fi; }
U='"hook_event_name":"UserPromptSubmit"'; S='"hook_event_name":"SessionStart"'; B=CLAUDE_CODE_ENVIRONMENT_KIND=bridge; C=CLAUDE_CODE_ENTRYPOINT=cli
p "título sin id (terminal)"       '"sessionTitle": "IAP migración · 89990c12"' $C "{$U,\"session_title\":\"IAP migración\",\"prompt\":\"hola\"}"
p "título sin id (app)"            '"sessionTitle": "IAP migración · 89990c12"' $B "{$U,\"session_title\":\"IAP migración\",\"prompt\":\"hola\"}"
p "título sin id al retomar"       '"sessionTitle": "IAP · 89990c12"' $B "{$S,\"source\":\"resume\",\"session_title\":\"IAP\"}"
p "ya lleva su id"                 '' $C "{$U,\"session_title\":\"IAP · 89990c12\",\"prompt\":\"hola\"}"
p "Fork: id de otra sesión"        '"sessionTitle": "IAP · 89990c12"' $B "{$S,\"source\":\"fork\",\"session_title\":\"IAP · 5135d32f\"}"
p "sin título, terminal"           '"sessionTitle": "Mira la web de IAP · 89990c12"' $C "{$U,\"prompt\":\"Mira la  web\\nde IAP\"}"
p "sin título, mensaje largo"      '… · 89990c12"' $C "{$U,\"prompt\":\"$(printf 'palabra %.0s' {1..30})\"}"
T=$(mktemp); trap 'rm -f "$T"' EXIT; printf '{"type":"user"}\n{"type":"user"}\n' > "$T"
p "sin título, terminal, ya empezado" '' $C "{$U,\"prompt\":\"sigue\",\"transcript_path\":\"$T\"}"
p "sin título, orden con barra"    '' $C "{$U,\"prompt\":\"/compact\"}"
p "sin título, app, al arrancar"   'set_session_title' $B "{$S,\"source\":\"startup\"}"
p "sin título, app, mensaje"       '' $B "{$U,\"prompt\":\"hola\"}"
p "tarea de Telegram"              '' "Z4_TAREA=x $C" "{$U,\"session_title\":\"tg-x\",\"prompt\":\"hola\"}"
p "claude -p"                      '' CLAUDE_CODE_ENTRYPOINT=sdk-cli "{$U,\"prompt\":\"hola\"}"
p "entrada rota"                   '' $C 'no es json'
echo "$((n-mal)) de $n"; [ $mal -eq 0 ]
