#!/bin/bash
# z4-instala-hook-error.sh — instala en agent-hz498 el hook Stop z4-hook-error (Carlos, 24-dic-2026: «debes ponerlo
# de forma que no se te olvide nunca»). Si Claude reconoce un error suyo y falta la causa, las opciones o la medida,
# le devuelve la respuesta una vez. Skill z4-error.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-error.sh \
#             ~agent/claude-config/scripts/z4-hook-error.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*hook-error*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-error.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-error /etc/claude-code/managed-settings.d/z4-hook-error.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST=/usr/local/lib/z4-hook-error
POLITICA=/etc/claude-code/managed-settings.d/z4-hook-error.json

/usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-error.py"
install -d -m 755 -o root -g root "$DEST"
install -m 755 -o root -g root "$AQUI/z4-hook-error.py" "$DEST/z4-hook-error.py"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
cat > "$TMP" <<EOF
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-error.py", "timeout": 10}]}]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

# Prueba: un error sin cerrar tiene que devolver la respuesta; uno completo o ya devuelto, no.
prueba() {
  printf '%s' "$1" | runuser -u agent -- /usr/bin/python3 -I -B "$DEST/z4-hook-error.py" | grep -c '"block"' || true
}
echo "Prueba: a medias -> $(prueba '{"last_assistant_message":"Error mío: no lo miré."}') (debe ser 1);" \
     "completo -> $(prueba '{"last_assistant_message":"Error mío. **Causa** x **Opciones** y **Medida** z"}') (debe ser 0);" \
     "segunda vez -> $(prueba '{"stop_hook_active":true,"last_assistant_message":"Error mío."}') (debe ser 0)"

ls -l "$DEST" "$POLITICA"
echo "Instalado. Dile a Claude que lo pruebe en un chat nuevo."
