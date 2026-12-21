#!/bin/bash
# z4-instala-titulo-id.sh — instala en agent-hz498 el hook z4-titulo-id (Carlos, 18-dic-2026).
# Al arrancar y en cada mensaje (salvo en las tareas de Telegram), pone a la derecha del título « · » y los
# 8 primeros del id local de la sesión. Desde el 21-dic-2026 lo pone el hook; antes solo se lo pedía a Claude.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly:
# los hooks del settings.json de usuario no se ejecutan (11-dic-2026 con el aviso de contexto; 18-dic-2026,
# «Test» y «Test 2» sin id con el hook en ~/.claude/settings.json).
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root (lee el .py de su misma carpeta):
#        sudo install -d -m 755 -o root -g root /usr/local/sbin/z4
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-titulo-id.sh \
#             ~agent/claude-config/agent-hz498/scripts/z4-titulo-id.py /usr/local/sbin/z4/
#      Al actualizar, antes del 1: sudo cp -a /usr/local/sbin/z4/z4-instala-titulo-id.sh{,.bck}; sudo cp -a /usr/local/sbin/z4/z4-titulo-id.py{,.bck}
#   2) Revisar esas copias (al actualizar, diff con los .bck); para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4-*titulo-id*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-titulo-id.sh
# Deshacer:       sudo rm -f /usr/local/bin/z4-titulo-id /etc/claude-code/managed-settings.d/z4-titulo-id.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
ORIGEN="$(cd "$(dirname "$0")" && pwd)/z4-titulo-id.py"
BIN=/usr/local/bin/z4-titulo-id
POLITICA=/etc/claude-code/managed-settings.d/z4-titulo-id.json

# Comprueba la sintaxis sin dejar __pycache__ en el repo.
/usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$ORIGEN"

install -m 755 -o root -g root "$ORIGEN" "$BIN"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
cat > "$TMP" <<EOF
{
  "hooks": {
    "SessionStart": [{"matcher": "startup|resume|fork", "hooks": [{"type": "command", "command": "/usr/bin/python3 -I $BIN", "timeout": 5}]}],
    "UserPromptSubmit": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I $BIN", "timeout": 5}]}]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

ls -l "$BIN" "$POLITICA"
echo "Instalado. Vale para las sesiones de Claude que se abran a partir de ahora."
