#!/bin/bash
# z4-instala-hook-contratado.sh — instala en agent-hz498 el hook Stop z4-hook-contratado (OK de Carlos, 1-ene-2027).
# Si la respuesta propone cada cuánto copiar o mantener una web, o dice lo que tiene contratado un cliente, sin una línea
# «Contratado:» con la fuente, la devuelve a Claude una vez. Nace del error del 1-ene-2027 con los niveles de copias.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-contratado.sh \
#             ~agent/claude-config/scripts/z4-hook-contratado.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*hook-contratado*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-contratado.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-contratado /etc/claude-code/managed-settings.d/z4-hook-contratado.json
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=/usr/local/lib/z4-hook-contratado
POLITICAS=/etc/claude-code/managed-settings.d
TMP=""

# prueba USUARIO JSON -> 1 si devuelve la respuesta, 0 si la deja pasar
prueba() {
  printf '%s' "$2" | runuser -u "$1" -- /usr/bin/python3 -I -B "$DEST/z4-hook-contratado.py" | grep -c '"block"' || true
}

principal() {
  [ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
  /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-contratado.py"
  install -d -m 755 -o root -g root "$DEST"
  install -m 755 -o root -g root "$AQUI/z4-hook-contratado.py" "$DEST/z4-hook-contratado.py"

  # Primero se prueba y solo si va bien se activa.
  TMP=$(mktemp -d)
  trap 'rm -rf "$TMP"' EXIT
  chmod 755 "$TMP"
  local dice='Recomiendo pasar la copia de ejemplo.com a mensual.'
  local mala="{\"last_assistant_message\":\"$dice\"}"
  local buena="{\"last_assistant_message\":\"$dice\\nContratado: no lo sé, lo pregunto a Nuria.\"}"
  local segunda="{\"last_assistant_message\":\"$dice\",\"stop_hook_active\":true}"
  local m b s o
  m=$(prueba agent "$mala"); b=$(prueba agent "$buena"); s=$(prueba agent "$segunda"); o=$(prueba telegram_agent "$mala")
  echo "Prueba: sin fuente -> $m (debe ser 1); con fuente -> $b (debe ser 0); segunda vez -> $s (debe ser 0); en Zentralita -> $o (debe ser 0)"
  [ "$m$b$s$o" = 1000 ] || { echo "La prueba no ha salido bien: NO se activa. Pásale esta salida a Claude." >&2; exit 1; }

  cat > "$TMP/politica.json" <<FIN
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-contratado.py", "timeout": 10}]}]
  }
}
FIN
  /usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP/politica.json"
  install -d -m 755 -o root -g root "$POLITICAS"
  install -m 644 -o root -g root "$TMP/politica.json" "$POLITICAS/z4-hook-contratado.json"
  ls -l "$DEST" "$POLITICAS/z4-hook-contratado.json"
  echo "Instalado."
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
