#!/bin/bash
# z4-instala-hook-mejora.sh — instala en agent-hz498 el hook Stop z4-hook-mejora (Carlos, 30-dic-2026: «lo ponemos con
# hook. La idea es siempre auto-mejorarse y mejorar el protocolo y docu»). Si Claude cierra una tarea («Qué falta») sin
# la línea «Para la próxima vez: …», le devuelve la respuesta una vez.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-mejora.sh \
#             ~agent/claude-config/scripts/z4-hook-mejora.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*hook-mejora*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-mejora.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-mejora /etc/claude-code/managed-settings.d/z4-hook-mejora.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST=/usr/local/lib/z4-hook-mejora
POLITICA=/etc/claude-code/managed-settings.d/z4-hook-mejora.json

/usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-mejora.py"
install -d -m 755 -o root -g root "$DEST"
install -m 755 -o root -g root "$AQUI/z4-hook-mejora.py" "$DEST/z4-hook-mejora.py"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
cat > "$TMP" <<EOF
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-mejora.py", "timeout": 10}]}]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

# Prueba: un cierre sin la línea tiene que devolver la respuesta; con ella o ya devuelto, no.
prueba() {
  printf '%s' "$1" | runuser -u agent -- /usr/bin/python3 -I -B "$DEST/z4-hook-mejora.py" | grep -c '"block"' || true
}
echo "Prueba: sin la línea -> $(prueba '{"last_assistant_message":"## Qué falta\nNada."}') (debe ser 1);" \
     "con ella -> $(prueba '{"last_assistant_message":"## Qué falta\nNada.\n**Para la próxima vez:** nada nuevo, porque x"}') (debe ser 0);" \
     "segunda vez -> $(prueba '{"stop_hook_active":true,"last_assistant_message":"## Qué falta"}') (debe ser 0)"

ls -l "$DEST" "$POLITICA"
echo "Instalado. Dile a Claude que lo pruebe en un chat nuevo."
