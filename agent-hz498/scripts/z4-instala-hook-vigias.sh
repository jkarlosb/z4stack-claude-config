#!/bin/bash
# z4-instala-hook-vigias.sh — instala en agent-hz498 el hook Stop z4-hook-vigias (OK de Carlos, 1-ene-2027).
# Si una respuesta da por activo un vigía o un aviso z4-* que está parado, la devuelve a Claude una vez.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-vigias.sh \
#             ~agent/claude-config/scripts/z4-hook-vigias.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*hook-vigias*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-vigias.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-vigias /etc/claude-code/managed-settings.d/z4-hook-vigias.json
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=/usr/local/lib/z4-hook-vigias
POLITICAS=/etc/claude-code/managed-settings.d
TMP=""

# prueba USUARIO JSON -> 1 si devuelve la respuesta, 0 si la deja pasar
prueba() {
  printf '%s' "$2" | runuser -u "$1" -- /usr/bin/python3 -I -B "$DEST/z4-hook-vigias.py" | grep -c '"block"' || true
}

principal() {
  [ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
  /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-vigias.py"
  install -d -m 755 -o root -g root "$DEST"
  install -m 755 -o root -g root "$AQUI/z4-hook-vigias.py" "$DEST/z4-hook-vigias.py"

  # Primero se prueba y solo si va bien se activa.
  # Los nombres salen del estado real: un temporizador parado y uno en marcha.
  local estado parado vivo m b s o
  estado=$(runuser -u agent -- /usr/bin/python3 -I -B "$DEST/z4-hook-vigias.py" --estado)
  parado=$(awk '$1 == "parado" {print $2; exit}' <<< "$estado")
  vivo=$(awk '$1 == "en-marcha" {print $2; exit}' <<< "$estado")
  [ -n "$parado" ] && [ -n "$vivo" ] || { echo "No hay un temporizador parado y otro en marcha con que probar: NO se activa. Pásale esta salida a Claude." >&2; exit 1; }
  local mala="{\"last_assistant_message\":\"El temporizador $parado sigue activo.\"}"
  local buena="{\"last_assistant_message\":\"El temporizador $vivo sigue activo.\"}"
  local segunda="{\"stop_hook_active\":true,\"last_assistant_message\":\"El temporizador $parado sigue activo.\"}"
  m=$(prueba agent "$mala"); b=$(prueba agent "$buena"); s=$(prueba agent "$segunda"); o=$(prueba telegram_agent "$mala")
  echo "Prueba: dice activo $parado (parado) -> $m (debe ser 1); $vivo (en marcha) -> $b (debe ser 0); segunda vez -> $s (debe ser 0); en Zentralita -> $o (debe ser 0)"
  [ "$m$b$s$o" = 1000 ] || { echo "La prueba no ha salido bien: NO se activa. Pásale esta salida a Claude." >&2; exit 1; }

  TMP=$(mktemp)
  trap 'rm -f "$TMP"' EXIT
  cat > "$TMP" <<FIN
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-vigias.py", "timeout": 10}]}]
  }
}
FIN
  /usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP"
  install -d -m 755 -o root -g root "$POLITICAS"
  install -m 644 -o root -g root "$TMP" "$POLITICAS/z4-hook-vigias.json"
  ls -l "$DEST" "$POLITICAS/z4-hook-vigias.json"
  echo "Instalado."
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
