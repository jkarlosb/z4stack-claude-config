#!/bin/bash
# z4-instala-hook-proveedor.sh — instala en agent-hz498 el hook z4-hook-proveedor (OK de Carlos, 27-dic-2026).
# Al terminar una respuesta que propone preguntar algo a un proveedor sin decir dónde se ha buscado antes en nuestra
# documentación, la devuelve para que Claude lo busque. Una sola vez por chat.
# Va en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia de los dos ficheros a una ruta de root:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-hook-proveedor.sh \
#             ~agent/claude-config/scripts/z4-hook-proveedor.py /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*proveedor*
#   3) Ejecutar la copia: sudo bash /usr/local/sbin/z4/z4-instala-hook-proveedor.sh
# Deshacer:       sudo rm -rf /usr/local/lib/z4-hook-proveedor /etc/claude-code/managed-settings.d/z4-hook-proveedor.json
set -euo pipefail

AQUI="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
DEST=/usr/local/lib/z4-hook-proveedor
POLITICAS=/etc/claude-code/managed-settings.d
TMP=""

# prueba USUARIO RESPUESTA TRANSCRIPT -> 1 si devuelve la respuesta, 0 si calla
prueba() {
  printf '{"hook_event_name":"Stop","last_assistant_message":"%s","transcript_path":"%s"}' "$2" "$3" \
    | runuser -u "$1" -- /usr/bin/python3 -I -B "$DEST/z4-hook-proveedor.py" | grep -c '"decision": "block"' || true
}

principal() {
  [ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
  /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/z4-hook-proveedor.py"
  install -d -m 755 -o root -g root "$DEST"
  install -m 755 -o root -g root "$AQUI/z4-hook-proveedor.py" "$DEST/z4-hook-proveedor.py"

  TMP=$(mktemp -d)
  trap 'rm -rf "$TMP"' EXIT
  chmod 755 "$TMP"
  echo '{"type":"user","message":{"content":"hola"}}' > "$TMP/sin.jsonl"
  echo '{"type":"user","isMeta":true,"message":{"content":"Stop hook feedback: z4-hook-proveedor: x"}}' > "$TMP/con.jsonl"

  # Primero se prueba y solo si va bien se activa.
  local a b c d e f
  local pide="Antes hay que preguntar a SiteGround."
  a=$(prueba agent "$pide" "$TMP/sin.jsonl")
  b=$(prueba agent "$pide" "$TMP/con.jsonl")
  c=$(prueba agent "$pide Buscado en nuestra documentación: Migraciones web, y no está." "$TMP/sin.jsonl")
  d=$(prueba agent "Hecho." "$TMP/sin.jsonl")
  e=$(prueba telegram_agent "$pide" "$TMP/sin.jsonl")
  f=$(prueba agent "Ayer te mandé a preguntar a SiteGround." "$TMP/sin.jsonl")
  echo "Prueba: propone preguntar -> $a (debe ser 1); ya avisado -> $b (0); con la línea -> $c (0); normal -> $d (0); en Zentralita -> $e (0); contar algo pasado -> $f (0)"
  [ "$a$b$c$d$e$f" = 100000 ] || { echo "La prueba no ha salido bien: NO se activa. Pásale esta salida a Claude." >&2; exit 1; }

  cat > "$TMP/politica.json" <<FIN
{
  "hooks": {
    "Stop": [{"hooks": [{"type": "command", "command": "/usr/bin/python3 -I -B $DEST/z4-hook-proveedor.py", "timeout": 10}]}]
  }
}
FIN
  /usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP/politica.json"
  install -d -m 755 -o root -g root "$POLITICAS"
  install -m 644 -o root -g root "$TMP/politica.json" "$POLITICAS/z4-hook-proveedor.json"
  ls -l "$DEST" "$POLITICAS/z4-hook-proveedor.json"
  echo "Instalado."
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
