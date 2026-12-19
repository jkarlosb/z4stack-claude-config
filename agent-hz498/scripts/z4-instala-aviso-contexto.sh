#!/bin/bash
# z4-instala-aviso-contexto.sh — instala en agent-hz498 el hook z4-aviso-contexto (Carlos, 11-dic-2026).
# DESDE EL 19-DIC-2026 EL AVISO SE INSTALA CON z4-instala-hooks-chat.sh (junto con z4-tarea-fichero), que enseña el diff
# y guarda el anterior. Este instalador queda como referencia: el z4-aviso-contexto.py de ahora ya no propone relevo.
# Avisa a Claude, al recibir cada mensaje, cuando la sesión pasa de 275k tokens (200k hasta el 15-dic-2026) (y cada 75k más) o se
# retoma una grande tras más de 1 h parada, para que proponga relevo (CLAUDE.md global, sección P).
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly:
# los hooks del settings.json de usuario no se ejecutan (comprobado el 11-dic-2026 con claude --debug).
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root (lee el .py de su misma carpeta):
#        sudo install -d -m 755 -o root -g root /usr/local/sbin/z4
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-aviso-contexto.sh \
#             ~agent/claude-config/agent-hz498/scripts/z4-aviso-contexto.py /usr/local/sbin/z4/
#      Al actualizar, antes del 1: sudo cp -a /usr/local/sbin/z4/z4-instala-aviso-contexto.sh{,.bck}; sudo cp -a /usr/local/sbin/z4/z4-aviso-contexto.py{,.bck}
#   2) Revisar esas copias (al actualizar, diff con los .bck); para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4-*aviso-contexto*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-aviso-contexto.sh
# Deshacer:       sudo rm -f /usr/local/bin/z4-aviso-contexto /etc/claude-code/managed-settings.d/z4-aviso-contexto.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
ORIGEN="$(cd "$(dirname "$0")" && pwd)/z4-aviso-contexto.py"
BIN=/usr/local/bin/z4-aviso-contexto
POLITICA=/etc/claude-code/managed-settings.d/z4-aviso-contexto.json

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
