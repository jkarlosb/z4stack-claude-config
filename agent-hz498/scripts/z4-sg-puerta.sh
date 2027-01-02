#!/usr/bin/env bash
# z4-sg-puerta.sh — ProxyCommand de los alias de SiteGround (~/.ssh/config): solo conecta si la firma de Carlos
# está vigente y sirve para esa cuenta. Sin firma no llega a tocar SiteGround: un acceso fallido puede bloquear nuestra IP.
# Uso en ~/.ssh/config:  ProxyCommand ~/claude-config/agent-hz498/scripts/z4-sg-puerta.sh %h %p [otro principal válido…]
#   web-sg-todas vale siempre; detrás del puerto, los demás que admite esa cuenta (p. ej. web-cornersalud).
# «sin-llave» como único principal: no conecta nunca. Va en los alias donde no consta que Carlos importara la llave
#   (2-ene-2027: se intentó entrar en uno y dio «Permission denied»). Al dar el acceso, se quita esa palabra.
# Certificado en otra ruta (sesiones tg-*): Z4_SG_CERT=<ruta> ssh -o CertificateFile=<ruta> <alias> …
set -euo pipefail
H=${1:?falta el servidor}; P=${2:?falta el puerto}; shift 2
CERT=${Z4_SG_CERT:-$HOME/.ssh/z4-siteground-ca-cert.pub}
no() { echo "z4-sg-puerta: NO conecto: $1. Pide a Carlos: z4-firma web-sg-todas +30m ~/.ssh/z4-ca-mac/llaves/z4-siteground-ca.pub \"<motivo>\"" >&2; exit 1; }
if [ "${1:-}" = sin-llave ]; then
  echo "z4-sg-puerta: NO conecto: en esta cuenta no consta que Carlos haya puesto la llave; una firma tampoco vale. Primero, darla de alta (skill z4-accesos-servidor)." >&2; exit 1
fi
[ -f "$CERT" ] || no "no existe $CERT"
INFO=$(ssh-keygen -Lf "$CERT" 2>/dev/null) || no "certificado ilegible"
DESDE=$(sed -n 's/.*Valid: from \([^ ]*\) to .*/\1/p' <<<"$INFO"); HASTA=$(sed -n 's/.*Valid: from .* to //p' <<<"$INFO")
[ -n "$DESDE" ] && [ -n "$HASTA" ] || no "certificado sin fechas"
AHORA=$(date +%s)
[ "$(date -d "$DESDE" +%s)" -le "$AHORA" ] || no "la firma empieza más tarde ($DESDE)"
[ "$(date -d "$HASTA" +%s)" -gt $((AHORA + 30)) ] || no "la firma caducó o está a punto ($HASTA)"
for q in web-sg-todas "$@"; do
  if grep -qxE "[[:space:]]+$q" <<<"$INFO"; then exec nc "$H" "$P"; fi
done
no "la firma es para otra cosa ($(sed -n 's/.*Key ID: //p' <<<"$INFO"))"
