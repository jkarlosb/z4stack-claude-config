#!/bin/bash
# Z4 (8-dic-2026): firma un certificado SSH con la CA del Mac (Secure Enclave, Touch ID) y lo comprueba.
# Uso: z4-firma.sh <principal> <duración> <llave.pub> [motivo]
#   p. ej.: z4-firma.sh root-foros +30m ~/Downloads/z4-foros-hz470.pub "actualizar plugins"
#           z4-firma.sh agent-staging +28d ~/Downloads/z4-staging-hz499.pub
#           z4-firma.sh web-z4studios +30m ~/.ssh/z4-ca-mac/llaves/z4-z4studios-com-hz455.pub "landing"
# Siempre -O clear y source-address de agent-hz498 (54.38.78.60); permit-pty solo en agent-*.
# Deja <llave>-cert.pub junto a la llave, lo comprueba, lo enseña y lo copia al portapapeles.
# Es para el Mac de Carlos (bash 3.2 de macOS). Copia en claude-config/agent-hz498/scripts/mac/.
# En el Mac vive en ~/.ssh/z4-ca-mac/z4-firma.sh (alias z4-firma). Para actualizarla, desde el clon de
# claude-config: git pull --ff-only && cp agent-hz498/scripts/mac/z4-firma.sh ~/.ssh/z4-ca-mac/
set -euo pipefail
CA=${Z4_CA:-$HOME/.ssh/z4-ca-mac/id_ecdsa_sk_rk}   # Z4_CA solo para pruebas
IP=54.38.78.60/32

[ $# -ge 3 ] || { sed -n '3,6p' "$0" | sed 's/^# *//' >&2; exit 2; }
P=$1; V=$2; PUB=$3; MOTIVO=${4:-}
case $P in agent-*|root-*|web-*) ;; *) echo "Principal raro: $P (se espera agent-<srv>, root-<srv> o web-<srv>)" >&2; exit 2 ;; esac
case $V in +[0-9]*[mhdw]) ;; *) echo "Duración rara: $V (p. ej. +30m, +3h, +28d)" >&2; exit 2 ;; esac
case $PUB in *.pub) [ -f "$PUB" ] || { echo "No existe: $PUB" >&2; exit 2; } ;; *) echo "No es un .pub: $PUB" >&2; exit 2 ;; esac

# Con la tapa cerrada no hay Touch ID y el chip devuelve una firma vacía sin dar error.
if command -v ioreg >/dev/null && ioreg -r -k AppleClamshellState -d 4 2>/dev/null | grep -q '"AppleClamshellState" = Yes'; then
  echo "La tapa del portátil está cerrada: ábrela y vuelve a lanzarlo." >&2; exit 3
fi

OPC=(-O clear -O "source-address=$IP")
case $P in agent-*) OPC+=(-O permit-pty) ;; esac
ID="$P $(date +%Y%m%d-%H%M)${MOTIVO:+ $MOTIVO}"
CERT=${PUB%.pub}-cert.pub
rm -f "$CERT"

echo "Pon el dedo en el Touch ID…"
SSH_SK_PROVIDER=/usr/lib/ssh-keychain.dylib ssh-keygen -s "$CA" -I "$ID" -n "$P" -V "$V" "${OPC[@]}" "$PUB"

if ! INFO=$(ssh-keygen -Lf "$CERT" 2>&1) || ! grep -q 'Signing CA:' <<<"$INFO"; then
  rm -f "$CERT"
  echo "ERROR: la firma no es válida (¿tapa cerrada?). Se ha borrado el certificado." >&2
  echo "$INFO" >&2
  exit 4
fi
grep -E 'Key ID|Valid|Signing CA' <<<"$INFO"
if command -v pbcopy >/dev/null; then pbcopy < "$CERT" && echo "Copiado al portapapeles. Pégaselo a Claude:"; fi
cat "$CERT"
