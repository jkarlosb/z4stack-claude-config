#!/bin/bash
# z4-instala-hook-copias.sh — instala en agent-hz498 el hook Stop z4-hook-copias (OK de Carlos, 1-ene-2027).
# Si la respuesta dice que una web o un servidor no tiene copias y en ese chat no se ha buscado en Drive ni en el
# inventario, devuelve la respuesta a Claude una vez. Nace del error del 31-dic-2026 con iosxtreme.com.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-copias.sh \
#             ~agent/claude-config/scripts/z4-hook-copias.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*hook-copias*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-copias.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-copias /etc/claude-code/managed-settings.d/z4-hook-copias.json
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=/usr/local/lib/z4-hook-copias
POLITICAS=/etc/claude-code/managed-settings.d
TMP=""

# prueba USUARIO JSON -> 1 si devuelve la respuesta, 0 si la deja pasar
prueba() {
  printf '%s' "$2" | runuser -u "$1" -- /usr/bin/python3 -I -B "$DEST/z4-hook-copias.py" | grep -c '"block"' || true
}

principal() {
  [ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
  /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-copias.py"
  install -d -m 755 -o root -g root "$DEST"
  install -m 755 -o root -g root "$AQUI/z4-hook-copias.py" "$DEST/z4-hook-copias.py"

  # Primero se prueba y solo si va bien se activa.
  TMP=$(mktemp -d)
  trap 'rm -rf "$TMP"' EXIT
  chmod 755 "$TMP"
  printf '%s\n' '{"type":"user"}' > "$TMP/vacio.jsonl"
  printf '%s\n' '{"type":"assistant","message":{"content":[{"type":"tool_use","name":"search_files","input":{"query":"ejemplo"}}]}}' > "$TMP/buscado.jsonl"
  chmod 644 "$TMP"/*.jsonl
  local dice='"last_assistant_message":"| | ejemplo.com |\n|---|---|\n| Copia en Drive | **Ninguna** |"'
  local mala="{$dice,\"transcript_path\":\"$TMP/vacio.jsonl\"}"
  local buena="{$dice,\"transcript_path\":\"$TMP/buscado.jsonl\"}"
  local segunda="{$dice,\"transcript_path\":\"$TMP/vacio.jsonl\",\"stop_hook_active\":true}"
  local serv="{\"last_assistant_message\":\"No hay copias de ejemplo-hz999\",\"transcript_path\":\"$TMP/buscado.jsonl\"}"
  local m b s o v
  v=$(prueba agent "$serv")
  m=$(prueba agent "$mala"); b=$(prueba agent "$buena"); s=$(prueba agent "$segunda"); o=$(prueba telegram_agent "$mala")
  echo "Prueba: sin haber buscado -> $m (debe ser 1); buscado -> $b (debe ser 0); segunda vez -> $s (debe ser 0); en Zentralita -> $o (debe ser 0); servidor buscado solo por su nombre -> $v (debe ser 1)"
  [ "$m$b$s$o$v" = 10001 ] || { echo "La prueba no ha salido bien: NO se activa. Pásale esta salida a Claude." >&2; exit 1; }

  cat > "$TMP/politica.json" <<FIN
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-copias.py", "timeout": 10}]}]
  }
}
FIN
  /usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP/politica.json"
  install -d -m 755 -o root -g root "$POLITICAS"
  install -m 644 -o root -g root "$TMP/politica.json" "$POLITICAS/z4-hook-copias.json"
  ls -l "$DEST" "$POLITICAS/z4-hook-copias.json"
  echo "Instalado."
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
