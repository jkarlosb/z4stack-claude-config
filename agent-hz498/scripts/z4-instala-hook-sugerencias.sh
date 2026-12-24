#!/bin/bash
# z4-instala-hook-sugerencias.sh — instala en agent-hz498 el hook z4-hook-sugerencias (Carlos, 20-dic-2026:
# «es TAN importante… haz algo para que nunca lo olvides»).
# Después de cada read_doc, read_file_content o download_file_content de Google, avisa a Claude si ha leído un Doc
# sin sugerencias (permiso de lector) o sin acceso, para que lo diga y pida a Carlos comentador de ese archivo, o si
# el conector no puede abrirlo por tamaño (z4-gdocs-gigante.py). Los fallos llegan por PostToolUseFailure (24-dic-2026).
# Nunca bloquea: solo añade contexto.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-sugerencias.sh \
#             ~agent/claude-config/scripts/z4-hook-sugerencias.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*sugerencias*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-sugerencias.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-sugerencias /etc/claude-code/managed-settings.d/z4-hook-sugerencias.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
AQUI="$(cd "$(dirname "$0")" && pwd)"
DEST=/usr/local/lib/z4-hook-sugerencias
POLITICA=/etc/claude-code/managed-settings.d/z4-hook-sugerencias.json

/usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-sugerencias.py"
install -d -m 755 -o root -g root "$DEST"
install -m 755 -o root -g root "$AQUI/z4-hook-sugerencias.py" "$DEST/z4-hook-sugerencias.py"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d

TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
cat > "$TMP" <<EOF
{
  "hooks": {
    "PostToolUse": [{"matcher": "mcp__claude_ai_Google_Docs__read_doc|mcp__claude_ai_Google_Drive__read_file_content|mcp__claude_ai_Google_Drive__download_file_content", "hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-sugerencias.py", "timeout": 10}]}],
    "PostToolUseFailure": [{"matcher": "mcp__claude_ai_Google_Docs__read_doc|mcp__claude_ai_Google_Drive__read_file_content|mcp__claude_ai_Google_Drive__download_file_content", "hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-sugerencias.py", "timeout": 10}]}]
  }
}
EOF
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
install -m 644 -o root -g root "$TMP" "$POLITICA"

# Prueba: un read_doc de lector tiene que avisar; uno de comentador, no.
prueba() {
  printf '{"tool_name":"mcp__claude_ai_Google_Docs__read_doc","tool_response":"{\\"suggestionsViewMode\\":\\"%s\\"}"}' "$1" \
    | runuser -u agent -- /usr/bin/python3 -I -B "$DEST/z4-hook-sugerencias.py" | grep -c 'AVISO' || true
}
fallo() {
  printf '{"hook_event_name":"PostToolUseFailure","tool_name":"mcp__claude_ai_Google_Docs__read_doc","tool_input":{"documentId":"%s"},"error":"%s"}' \
    "0123456789abcdefghijABCDEFGHIJ" "$1" | runuser -u agent -- /usr/bin/python3 -I -B "$DEST/z4-hook-sugerencias.py" | grep -c "$2" || true
}
echo "Prueba: gigante -> $(fallo 'The operation timed out.' z4-gdocs-gigante) (debe ser 1); sin acceso -> $(fallo 'Document not found or unavailable.' 'no tienes acceso') (debe ser 1)"
echo "Prueba: lector -> $(prueba PREVIEW_WITHOUT_SUGGESTIONS) (debe ser 1); comentador -> $(prueba SUGGESTIONS_INLINE) (debe ser 0)"

ls -l "$DEST" "$POLITICA"
echo "Instalado. Dile a Claude que lo compruebe con un read_doc real."
