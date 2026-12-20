#!/bin/bash
# z4-instala-ajustes-protegidos.sh — lleva a la política gestionada de agent-hz498 (root) los dos ajustes de Claude Code
# que protegen algo y que agent podía cambiar en su ~/.claude/settings.json (Carlos, 20-dic-2026):
#   - permissions.deny de responder y reenviar con el conector de Gmail (regla «Nunca» de soporte@, 10-dic-2026);
#   - cleanupPeriodDays = 36500, para que Claude Code no borre las conversaciones viejas (~/.claude/projects/*.jsonl).
# Según la documentación oficial (code.claude.com/docs/en/settings y managed-settings, leída el 20-dic-2026):
# nada de los ficheros de usuario pisa una clave gestionada, un deny gestionado no lo levanta ningún allow, y los
# ficheros de managed-settings.d/ se fusionan con managed-settings.json (las listas se unen).
# Los mismos valores siguen también en ~/.claude/settings.json: no estorban, y si se quitan de ahí no pasa nada.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-ajustes-protegidos.sh /usr/local/sbin/z4/
#   2) Revisar esa copia; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4-instala-ajustes-protegidos.sh
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-ajustes-protegidos.sh
# Deshacer:  sudo rm /etc/claude-code/managed-settings.d/z4-ajustes-protegidos.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
POLITICA=/etc/claude-code/managed-settings.d/z4-ajustes-protegidos.json
[ -e "$POLITICA" ] && { echo "Ya existe $POLITICA: no se pisa. Míralo y, si hay que cambiarlo, bórralo antes." >&2; exit 1; }
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
cat > "$TMP" <<'EOF'
{
  "cleanupPeriodDays": 36500,
  "permissions": {
    "deny": ["mcp__claude_ai_Gmail__reply", "mcp__claude_ai_Gmail__forward"]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; d = json.load(open(sys.argv[1])); assert d["cleanupPeriodDays"] == 36500 and len(d["permissions"]["deny"]) == 2' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

ls -l "$POLITICA"
echo "Instalado. agent puede leerlo pero no cambiarlo:"
runuser -u agent -- test -w "$POLITICA" && echo "  MAL: agent puede escribirlo" || echo "  bien: agent no puede escribirlo"
echo "Comprueba en una sesión nueva con /permissions que las dos reglas salen como gestionadas (managed)."
