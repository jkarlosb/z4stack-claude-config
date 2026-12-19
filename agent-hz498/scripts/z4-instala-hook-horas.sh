#!/bin/bash
# z4-instala-hook-horas.sh — instala en agent-hz498 el hook z4-hook-horas (OK de Carlos, 19-dic-2026).
# Antes de cada Edit, Write o MultiEdit en un CLAUDE.md o en un .md dentro de .claude/, para la escritura si
# el texto nuevo trae una hora de hoy posterior a la actual (regla «Fechas, siempre de `date`», global, I).
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly:
# los hooks del settings.json de usuario no se ejecutan (comprobado otra vez el 19-dic-2026 con este hook).
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los tres ficheros a una ruta de root (lee los .py de su misma carpeta):
#        sudo install -d -m 755 -o root -g root /usr/local/sbin/z4
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-horas.sh \
#             ~agent/claude-config/scripts/z4-hook-horas.py ~agent/claude-config/scripts/z4_fechas.py /usr/local/sbin/z4/
#      Al actualizar, antes del 1: sudo cp -a /usr/local/sbin/z4/z4-hook-horas.py{,.bck} (y los otros dos)
#   2) Revisar esas copias (al actualizar, diff con los .bck); para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*horas* /usr/local/sbin/z4/z4_fechas.py
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-horas.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-horas /etc/claude-code/managed-settings.d/z4-hook-horas.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST=/usr/local/lib/z4-hook-horas
POLITICA=/etc/claude-code/managed-settings.d/z4-hook-horas.json

# Comprueba la sintaxis sin dejar __pycache__ en ningún sitio.
for f in z4-hook-horas.py z4_fechas.py; do
  /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/$f"
done

install -d -m 755 -o root -g root "$DEST"
install -m 755 -o root -g root "$AQUI/z4-hook-horas.py" "$DEST/z4-hook-horas.py"
install -m 644 -o root -g root "$AQUI/z4_fechas.py" "$DEST/z4_fechas.py"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
cat > "$TMP" <<EOF
{
  "hooks": {
    "PreToolUse": [{"matcher": "Edit|Write|MultiEdit", "hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-horas.py", "timeout": 10}]}]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

# Prueba: una hora de hoy dentro de una hora tiene que parar (sale con 2); una de hace una hora, pasar (0).
export TZ=Europe/Madrid
H=$(date -d '+1 hour' '+%H'); P=$(date -d '-1 hour' '+%H'); D=$(date '+%d/%m/%Y')
prueba() {
  printf '{"tool_name":"Edit","tool_input":{"file_path":"/x/.claude/p.md","new_string":"(%s, %s)"}}' "$D" "$1" \
    | runuser -u agent -- /usr/bin/python3 -I -B "$DEST/z4-hook-horas.py" >/dev/null 2>&1 && echo 0 || echo $?
}
F=$(prueba "$H:1x"); A=$(prueba "$P:0x")
if [ "$H" = "00" ] || [ "$P" = "23" ]; then echo "Cerca de medianoche: la prueba no vale, repítela más tarde." >&2; fi
echo "Prueba: hora futura -> $F (debe ser 2); hora pasada -> $A (debe ser 0)"

ls -l "$DEST" "$POLITICA"
echo "Instalado. Vale para las sesiones de Claude que se abran a partir de ahora."
