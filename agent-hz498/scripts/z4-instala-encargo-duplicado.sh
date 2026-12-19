#!/bin/bash
# z4-instala-encargo-duplicado.sh — instala en agent-hz498 el hook z4-encargo-duplicado (Carlos, 19-dic-2026).
# Con el primer mensaje de una sesión, avisa si otra sesión de las últimas 12 h empezó con el mismo mensaje
# (a esta al momento y a la otra con su siguiente mensaje), para que Claude pregunte a Carlos cuál sigue.
# 18-dic-2026: dos pares de sesiones con el mismo encargo; Carlos aprobó dos planes y se construyó el que no llevaba el tope.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly:
# los hooks del settings.json de usuario no se ejecutan (comprobado el 11-dic-2026 con claude --debug).
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root (lee el .py de su misma carpeta):
#        sudo install -d -m 755 -o root -g root /usr/local/sbin/z4
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-encargo-duplicado.sh \
#             ~agent/claude-config/agent-hz498/scripts/z4-encargo-duplicado.py /usr/local/sbin/z4/
#      Al actualizar, antes del 1: sudo cp -a /usr/local/sbin/z4/z4-instala-encargo-duplicado.sh{,.bck}; sudo cp -a /usr/local/sbin/z4/z4-encargo-duplicado.py{,.bck}
#   2) Revisar esas copias (al actualizar, diff con los .bck); para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4-*encargo-duplicado*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-encargo-duplicado.sh
# Deshacer:       sudo rm -f /usr/local/bin/z4-encargo-duplicado /etc/claude-code/managed-settings.d/z4-encargo-duplicado.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
ORIGEN="$(cd "$(dirname "$0")" && pwd)/z4-encargo-duplicado.py"
BIN=/usr/local/bin/z4-encargo-duplicado
POLITICA=/etc/claude-code/managed-settings.d/z4-encargo-duplicado.json

# Comprueba la sintaxis sin dejar __pycache__ en el repo.
/usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$ORIGEN"

install -m 755 -o root -g root "$ORIGEN" "$BIN"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
cat > "$TMP" <<EOF
{
  "hooks": {
    "UserPromptSubmit": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I $BIN", "timeout": 5}]}]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

ls -l "$BIN" "$POLITICA"
echo "Instalado. Vale para las sesiones de Claude que se abran a partir de ahora."
