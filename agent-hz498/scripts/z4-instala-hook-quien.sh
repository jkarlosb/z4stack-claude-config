#!/bin/bash
# z4-instala-hook-quien.sh — instala en agent-hz498 el hook Stop z4-hook-quien (OK de Carlos, 31-dic-2026).
# Si algún punto de «[n] Qué necesito de ti» no empieza por «Tú:», «¿OK?», «Decide:» o «Dime:», devuelve la
# respuesta a Claude una vez. Desde el 1-ene-2027, también si un punto nombra un documento sin su enlace. Regla en ~agent/.claude/output-styles/z4-formato.md, «Cierre».
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-quien.sh \
#             ~agent/claude-config/scripts/z4-hook-quien.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*hook-quien*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-quien.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-quien /etc/claude-code/managed-settings.d/z4-hook-quien.json
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=/usr/local/lib/z4-hook-quien
POLITICAS=/etc/claude-code/managed-settings.d
TMP=""

# prueba USUARIO JSON -> 1 si devuelve la respuesta, 0 si la deja pasar
prueba() {
  printf '%s' "$2" | runuser -u "$1" -- /usr/bin/python3 -I -B "$DEST/z4-hook-quien.py" | grep -c '"block"' || true
}

principal() {
  [ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
  /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-quien.py"
  install -d -m 755 -o root -g root "$DEST"
  install -m 755 -o root -g root "$AQUI/z4-hook-quien.py" "$DEST/z4-hook-quien.py"

  # Primero se prueba y solo si va bien se activa.
  local mala='{"last_assistant_message":"**[9] Qué necesito de ti**\n1. **(A)** Instalar el aviso."}'
  local buena='{"last_assistant_message":"**[9] Qué necesito de ti**\n1. **(A) Tú:** instala el aviso.\n2. **(B)** **¿OK?** a que lo cambie yo."}'
  local segunda='{"stop_hook_active":true,"last_assistant_message":"**[9] Qué necesito de ti**\n1. Instalar el aviso."}'
  local enlace='{"last_assistant_message":"**[9] Qué necesito de ti**\n1. **(A) Tú:** actualiza el índice del documento."}'
  local m b s o e
  m=$(prueba agent "$mala"); b=$(prueba agent "$buena"); s=$(prueba agent "$segunda"); o=$(prueba telegram_agent "$mala")
  e=$(prueba agent "$enlace")
  echo "Prueba: sin decir quién -> $m (debe ser 1); bien -> $b (debe ser 0); segunda vez -> $s (debe ser 0); en Zentralita -> $o (debe ser 0); documento sin enlace -> $e (debe ser 1)"
  [ "$m$b$s$o$e" = 10001 ] || { echo "La prueba no ha salido bien: NO se activa. Pásale esta salida a Claude." >&2; exit 1; }

  TMP=$(mktemp)
  trap 'rm -f "$TMP"' EXIT
  cat > "$TMP" <<FIN
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-quien.py", "timeout": 10}]}]
  }
}
FIN
  /usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
  install -d -m 755 -o root -g root "$POLITICAS"
  install -m 644 -o root -g root "$TMP" "$POLITICAS/z4-hook-quien.json"
  ls -l "$DEST" "$POLITICAS/z4-hook-quien.json"
  echo "Instalado."
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
