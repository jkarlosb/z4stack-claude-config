#!/bin/bash
# z4-instala-hook-root.sh — instala en agent-hz498 el hook Stop z4-hook-root (OK de Carlos, 31-dic-2026). Si Claude
# pide una firma de root sin decir por qué no basta el usuario estándar, le devuelve la respuesta una vez.
# Skill z4-accesos-servidor. Mismo patrón que z4-instala-hook-error.sh.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-root.sh \
#             ~agent/claude-config/scripts/z4-hook-root.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*hook-root*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-root.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-root /etc/claude-code/managed-settings.d/z4-hook-root.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST=/usr/local/lib/z4-hook-root
POLITICA=/etc/claude-code/managed-settings.d/z4-hook-root.json

/usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-root.py"
install -d -m 755 -o root -g root "$DEST"
install -m 755 -o root -g root "$AQUI/z4-hook-root.py" "$DEST/z4-hook-root.py"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
cat > "$TMP" <<EOF
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-root.py", "timeout": 10}]}]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

# Prueba: una orden de root sin explicar tiene que devolver la respuesta; explicada o ya devuelta, no.
prueba() {
  printf '%s' "$1" | runuser -u agent -- /usr/bin/python3 -I -B "$DEST/z4-hook-root.py" | grep -c '"block"' || true
}
echo "Prueba: sin explicar -> $(prueba '{"last_assistant_message":"z4-firma root-foros +30m x/z4-foros-hz470.pub"}') (debe ser 1);" \
     "explicada -> $(prueba '{"last_assistant_message":"z4-firma root-foros +30m x. Por qué no basta el estándar: y"}') (debe ser 0);" \
     "segunda vez -> $(prueba '{"stop_hook_active":true,"last_assistant_message":"z4-firma root-foros +30m x"}') (debe ser 0)"

ls -l "$DEST" "$POLITICA"
echo "Instalado. Dile a Claude que lo pruebe en un chat nuevo."
