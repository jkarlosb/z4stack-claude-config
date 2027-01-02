#!/bin/bash
# z4-instala-hook-fichas.sh — instala en agent-hz498 el hook z4-hook-fichas (Carlos, 24-dic-2026): la ficha de una web
# (~agent/work/fichas/.claude/<dominio>.md) llega a Claude antes de hablar de ella o de entrar, y al acabar se le pide
# documentar y revisarla. Qué hace en cada momento, en la cabecera de z4-hook-fichas.py.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-fichas.sh \
#             ~agent/claude-config/scripts/z4-hook-fichas.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*hook-fichas*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-fichas.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-fichas /etc/claude-code/managed-settings.d/z4-hook-fichas.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST=/usr/local/lib/z4-hook-fichas
POLITICA=/etc/claude-code/managed-settings.d/z4-hook-fichas.json

/usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-fichas.py"
install -d -m 755 -o root -g root "$DEST"
install -m 755 -o root -g root "$AQUI/z4-hook-fichas.py" "$DEST/z4-hook-fichas.py"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
ORDEN='{"type": "command", "command": "/usr/bin/python3 -I -B '"$DEST"'/z4-hook-fichas.py", "timeout": 10}'
cat > "$TMP" <<EOF
{
  "hooks": {
    "UserPromptSubmit": [{"hooks": [$ORDEN]}],
    "PreToolUse": [{"matcher": "Bash|Read|mcp__claude_ai_Google_Docs__update_doc", "hooks": [$ORDEN]}],
    "Stop": [{"hooks": [$ORDEN]}],
    "SessionStart": [{"matcher": "compact", "hooks": [$ORDEN]}]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

# Prueba como agent, sin entrar en ningún servidor: solo se le pregunta al hook qué haría.
SES="prueba-instalador-$$"
prueba() { printf '%s' "$1" | runuser -u agent -- env HOME=/home/agent /usr/bin/python3 -I -B "$DEST/z4-hook-fichas.py" | grep -c "$2" || true; }
ENTRA='{"session_id":"'$SES'","hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":"ssh iap-hz512 id"}}'
echo "Prueba: primera entrada por SSH -> $(prueba "$ENTRA" 'z4-servidores') (debe ser 1)"
echo "        entrar sin ficha leída -> $(prueba "$ENTRA" '"deny"') (debe ser 1)"
sleep 3
echo "        repetir la orden       -> $(prueba "$ENTRA" '"deny"') (debe ser 0)"
echo "        hablar de otra web     -> $(prueba '{"session_id":"'$SES'","hook_event_name":"UserPromptSubmit","prompt":"mira z4studios.com"}' 'z4-ficha') (debe ser 1)"
rm -f "/home/agent/.cache/z4-fichas/$SES.json"

ls -l "$DEST" "$POLITICA"
echo "Instalado. Dile a Claude que lo pruebe en un chat nuevo."
