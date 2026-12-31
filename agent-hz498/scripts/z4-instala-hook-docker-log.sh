#!/bin/bash
# z4-instala-hook-docker-log.sh — instala en agent-hz498 el hook PreToolUse z4-hook-docker-log (OK de Carlos, 31-dic-2026).
# Rechaza una orden de Claude con un docker run que guarde su salida en el disco del servidor (por qué, en la cabecera
# del hook). Skill z4-copia-drive. Mismo patrón que z4-instala-hook-root.sh.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-docker-log.sh \
#             ~agent/claude-config/scripts/z4-hook-docker-log.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*hook-docker-log*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-docker-log.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-docker-log /etc/claude-code/managed-settings.d/z4-hook-docker-log.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST=/usr/local/lib/z4-hook-docker-log
POLITICA=/etc/claude-code/managed-settings.d/z4-hook-docker-log.json

/usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-docker-log.py"
install -d -m 755 -o root -g root "$DEST"
install -m 755 -o root -g root "$AQUI/z4-hook-docker-log.py" "$DEST/z4-hook-docker-log.py"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
cat > "$TMP" <<EOF
{
  "hooks": {
    "PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-docker-log.py", "timeout": 10}]}]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

# Prueba como agent: solo se le pregunta al hook qué haría; no se ejecuta ninguna orden de Docker.
prueba() {
  printf '{"tool_name":"Bash","tool_input":{"command":"%s"}}' "$1" \
    | runuser -u agent -- /usr/bin/python3 -I -B "$DEST/z4-hook-docker-log.py" | grep -c '"deny"' || true
}
echo "Prueba: sin la opción -> $(prueba 'docker run --rm img cat x') (debe ser 1);" \
     "con la opción -> $(prueba 'docker run --rm --log-driver none img cat x') (debe ser 0);" \
     "otra orden -> $(prueba 'ls -la') (debe ser 0)"

ls -l "$DEST" "$POLITICA"
echo "Instalado. Dile a Claude que lo pruebe en un chat nuevo."
