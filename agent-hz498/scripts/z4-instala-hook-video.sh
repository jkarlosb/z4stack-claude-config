#!/bin/bash
# z4-instala-hook-video.sh — instala en agent-hz498 el hook z4-hook-video (OK de Carlos, 27-dic-2026:
# «necesito que te acuerdes SIEMPRE que te dé un vídeo»).
# Al llegar un mensaje con un enlace de vídeo, recuerda a Claude que no puede verlo y que pida la transcripción
# antes de nada, con el enlace ya preparado. Nunca bloquea: solo añade contexto.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-video.sh \
#             ~agent/claude-config/scripts/z4-hook-video.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*video*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-video.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-video /etc/claude-code/managed-settings.d/z4-hook-video.json
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=/usr/local/lib/z4-hook-video
POLITICAS=/etc/claude-code/managed-settings.d
TMP=""

# prueba USUARIO MENSAJE -> 1 si avisa, 0 si calla
prueba() {
  printf '{"hook_event_name":"UserPromptSubmit","prompt":"%s"}' "$2" \
    | runuser -u "$1" -- /usr/bin/python3 -I -B "$DEST/z4-hook-video.py" | grep -c 'watch?v=uPHs0jkGPyM' || true
}

principal() {
  [ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
  /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-video.py"
  install -d -m 755 -o root -g root "$DEST"
  install -m 755 -o root -g root "$AQUI/z4-hook-video.py" "$DEST/z4-hook-video.py"

  # Primero se prueba y solo si va bien se activa.
  local si no otro
  si=$(prueba agent "mira https://youtube.com/shorts/uPHs0jkGPyM?is=x")
  no=$(prueba agent "mira esto")
  otro=$(prueba telegram_agent "mira https://youtu.be/uPHs0jkGPyM")
  echo "Prueba: con vídeo -> $si (debe ser 1); sin vídeo -> $no (debe ser 0); en Zentralita -> $otro (debe ser 0)"
  [ "$si$no$otro" = 100 ] || { echo "La prueba no ha salido bien: NO se activa. Pásale esta salida a Claude." >&2; exit 1; }

  TMP=$(mktemp)
  trap 'rm -f "$TMP"' EXIT
  cat > "$TMP" <<FIN
{
  "hooks": {
    "UserPromptSubmit": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-video.py", "timeout": 10}]}]
  }
}
FIN
  /usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
  install -d -m 755 -o root -g root "$POLITICAS"
  install -m 644 -o root -g root "$TMP" "$POLITICAS/z4-hook-video.json"
  ls -l "$DEST" "$POLITICAS/z4-hook-video.json"
  echo "Instalado."
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
