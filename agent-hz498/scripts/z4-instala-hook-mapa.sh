#!/bin/bash
# z4-instala-hook-mapa.sh — instala en agent-hz498 el hook z4-hook-mapa (OK de Carlos, 27-dic-2026).
# Al terminar una respuesta que recomienda algo, si en ese chat no se ha usado z4-cerebro-donde.py, la devuelve una
# vez para que Claude mire antes lo que ya está escrito. Una sola vez por chat.
# Desde el 28-dic-2026 devuelve también, cada vez, la recomendación sin la línea «Sin comprobar:» (OK de Carlos).
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-mapa.sh \
#             ~agent/claude-config/scripts/z4-hook-mapa.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*mapa*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-mapa.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-mapa /etc/claude-code/managed-settings.d/z4-hook-mapa.json
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=/usr/local/lib/z4-hook-mapa
POLITICAS=/etc/claude-code/managed-settings.d
TMP=""

# prueba USUARIO RESPUESTA TRANSCRIPT -> 1 si devuelve la respuesta, 0 si calla
prueba() {
  printf '{"hook_event_name":"Stop","last_assistant_message":"%s","transcript_path":"%s"}' "$2" "$3" \
    | runuser -u "$1" -- /usr/bin/python3 -I -B "$TMP/z4-hook-mapa.py" | grep -c '"decision": "block"' || true
}

principal() {
  [ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
  /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-mapa.py"
  TMP=$(mktemp -d)
  trap 'rm -rf "$TMP"' EXIT
  chmod 755 "$TMP"
  install -m 755 -o root -g root "$AQUI/z4-hook-mapa.py" "$TMP/z4-hook-mapa.py"
  echo '{"type":"user","message":{"content":"hola"}}' > "$TMP/sin.jsonl"
  echo '{"type":"assistant","message":{"content":[{"type":"tool_use","name":"Bash","input":{"command":"z4-cerebro-donde.py MCP"}}]}}' > "$TMP/con.jsonl"

  # Primero se prueba una copia y solo si va bien se sustituye la instalada.
  local a b c d e
  a=$(prueba agent "Recomiendo A. Tipo: reversible. Sin comprobar: nada" "$TMP/sin.jsonl")
  b=$(prueba agent "Recomiendo A. Tipo: reversible. Sin comprobar: nada" "$TMP/con.jsonl")
  c=$(prueba agent "Hecho." "$TMP/sin.jsonl")
  d=$(prueba telegram_agent "Recomiendo A. Tipo: reversible" "$TMP/sin.jsonl")
  e=$(prueba agent "Recomiendo A. Tipo: reversible" "$TMP/con.jsonl")
  echo "Prueba: recomienda sin buscar -> $a (debe ser 1); tras buscar -> $b (0); sin recomendar -> $c (0); en Zentralita -> $d (0); falta «Sin comprobar:» -> $e (1)"
  [ "$a$b$c$d$e" = 10001 ] || { echo "La prueba no ha salido bien: NO se cambia nada. Pásale esta salida a Claude." >&2; exit 1; }

  install -d -m 755 -o root -g root "$DEST"
  install -m 755 -o root -g root "$TMP/z4-hook-mapa.py" "$DEST/z4-hook-mapa.py"
  cat > "$TMP/politica.json" <<FIN
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-mapa.py", "timeout": 10}]}]
  }
}
FIN
  /usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP/politica.json"
  install -d -m 755 -o root -g root "$POLITICAS"
  install -m 644 -o root -g root "$TMP/politica.json" "$POLITICAS/z4-hook-mapa.json"
  ls -l "$DEST" "$POLITICAS/z4-hook-mapa.json"
  echo "Instalado."
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
