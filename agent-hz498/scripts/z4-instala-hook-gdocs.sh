#!/bin/bash
# z4-instala-hook-gdocs.sh — instala en agent-hz498 el hook z4-hook-gdocs (Carlos, 27-dic-2026, opción A).
# Cuando Claude llama a update_doc de Google Docs con «z4_entrada», el hook genera el lote con z4-gdocs-entrada.py
# y lo pone en la llamada, para no copiarlo a mano. Sin llaves: sale por el conector de siempre (agent-claudina@).
# Solo sugerencias, y no aprueba la llamada: la siguen revisando el modo auto y los permisos.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los cuatro ficheros a una carpeta de root, revisarlos y cotejar sha256sum con Claude.
#   2) sudo bash <carpeta de root>/z4-instala-hook-gdocs.sh
# Si cambia z4-gdocs-entrada.py o z4_fechas.py, hay que repetirlo: el hook usa sus propias copias.
# Deshacer: sudo rm -rf /usr/local/lib/z4-hook-gdocs /etc/claude-code/managed-settings.d/z4-hook-gdocs.json
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=/usr/local/lib/z4-hook-gdocs
POLITICA=/etc/claude-code/managed-settings.d/z4-hook-gdocs.json
FICHEROS=(z4-hook-gdocs.py z4-gdocs-entrada.py z4_fechas.py)
TMP=""

como_agent() { runuser -u agent -- "$@"; }

# llamada REQUESTS → lo que contesta el hook instalado, ejecutado como agent
llamada() {
  printf '{"tool_name":"mcp__claude_ai_Google_Docs__update_doc","tool_input":{"documentId":"PRUEBA","requests":%s,"writeControl":{"writeMode":"SUGGEST","requiredRevisionId":"R"}}}' "$1" \
    | como_agent /usr/bin/python3 -I -B "$DEST/z4-hook-gdocs.py"
}

principal() {
  [ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
  local f normal mala
  for f in "${FICHEROS[@]}"; do
    /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1], encoding="utf-8").read(), sys.argv[1], "exec")' "$AQUI/$f"
  done
  TMP=$(mktemp)
  trap 'rm -f "$TMP"' EXIT
  cat > "$TMP" <<EOF
{
  "hooks": {
    "PreToolUse": [{"matcher": "mcp__claude_ai_Google_Docs__update_doc", "hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-gdocs.py", "timeout": 20}]}]
  }
}
EOF
  /usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"

  install -d -m 755 -o root -g root "$DEST"
  for f in "${FICHEROS[@]}"; do install -m 755 -o root -g root "$AQUI/$f" "$DEST/$f"; done

  # Antes de activarlo: una llamada normal pasa sin tocar y una con la ruta mal se rechaza.
  normal=$(llamada '[{"insertText":{"location":{"index":1},"text":"x"}}]')
  mala=$(llamada '[{"z4_entrada":{"md":"/etc/hostname","at":1,"sesion":"x"}}]')
  if [ -n "$normal" ] || ! grep -q '"permissionDecision": "deny"' <<< "$mala"; then
    echo "La prueba ha fallado: no se activa. Normal: «$normal». Mala: «$mala»" >&2
    exit 1
  fi
  echo "Prueba: llamada normal, sin tocar; ruta fuera de sitio, rechazada."

  install -d -m 755 -o root -g root "$(dirname "$POLITICA")"
  install -m 644 -o root -g root "$TMP" "$POLITICA"
  ls -l "$DEST" "$POLITICA"
  echo "Instalado. Dile a Claude que lo compruebe en un documento de prueba."
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
