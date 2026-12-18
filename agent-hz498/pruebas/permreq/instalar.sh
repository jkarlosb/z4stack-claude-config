#!/bin/bash
# instalar.sh [--quitar] — pone (o quita) el hook de prueba z4-prueba-permreq en la política gestionada de agent-hz498.
# Ejecutar como root desde la copia congelada del commit (/usr/local/sbin/z4/permreq-<commit>), nunca desde ~agent.
# Deshacer: este mismo script con --quitar (o: rm /etc/claude-code/managed-settings.d/z4-prueba-permreq.json /usr/local/bin/z4-prueba-permreq).
set -euo pipefail
[ "$(id -u)" = 0 ] || { echo "Como root" >&2; exit 1; }
cd "$(dirname "$0")"
J=/etc/claude-code/managed-settings.d/z4-prueba-permreq.json; B=/usr/local/bin/z4-prueba-permreq
if [ "${1:-}" = --quitar ]; then rm -fv "$J" "$B"; exit 0; fi
/usr/bin/jq -e . z4-prueba-permreq.json >/dev/null
bash -n z4-prueba-permreq
install -m 755 -o root -g root z4-prueba-permreq "$B"
install -m 644 -o root -g root z4-prueba-permreq.json "$J"
ls -l "$B" "$J"; sha256sum "$B" "$J"
