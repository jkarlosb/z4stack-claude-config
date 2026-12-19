#!/usr/bin/env bash
# z4-url-publica.sh — ¿se puede descargar desde fuera un fichero que debería ser privado?
# Pregunta SOLO al servidor de origen, saltándose la CDN (Cloudflare): curl --resolve a la IP del
# hosting y solo cabeceras (HEAD). Así la comprobación no deja el fichero en la caché de la CDN.
# (Carlos, 19-dic-2026: dos curl -I a través de Cloudflare dejaron en su caché una copia de la BD
#  de somoslievre; ya fuera de la web, la seguía sirviendo la caché.)
#
# Uso:  z4-url-publica.sh <url> <origen>
#   <origen>: IP o nombre del servidor de la web (p. ej. c121554.sgvps.net en SiteGround, el HostName
#             de su alias en ~/.ssh/config), NUNCA el dominio de la web (resolvería a Cloudflare).
# Salida: código HTTP del origen y, si es 200, tipo y tamaño. Salida 0 = privado (no 2xx),
#         1 = PÚBLICO (2xx), 2 = error de uso o de conexión.
# Para mirar si la CDN ya lo tiene en caché (sin llenarla si el origen ya da 403/404):
#   curl -4 -s -I <url> | grep -i cf-cache-status   (solo DESPUÉS de que el origen dé 403/404)
set -u
URL="${1:-}"; ORIGEN="${2:-}"
[[ "$URL" =~ ^https?://([^/:]+)(:([0-9]+))?(/.*)?$ ]] && [ -n "$ORIGEN" ] || {
  echo "uso: z4-url-publica.sh <url> <IP o nombre del servidor de origen>"; exit 2; }
HOST="${BASH_REMATCH[1]}"
if [[ "$URL" == https://* ]]; then PUERTO="${BASH_REMATCH[3]:-443}"; else PUERTO="${BASH_REMATCH[3]:-80}"; fi
if [[ "$ORIGEN" =~ ^[0-9.]+$ ]]; then IP="$ORIGEN"
else IP=$(getent ahostsv4 "$ORIGEN" | awk 'NR==1{print $1}'); fi
[ -n "$IP" ] || { echo "ERROR: no resuelvo el origen $ORIGEN"; exit 2; }
[ "$ORIGEN" = "$HOST" ] && { echo "ERROR: el origen no puede ser el dominio de la web (pasaría por la CDN)"; exit 2; }
CAB=$(curl -4 -s -k -I --max-time 30 --resolve "$HOST:$PUERTO:$IP" "$URL") || { echo "ERROR: sin respuesta de $IP"; exit 2; }
COD=$(printf '%s\n' "$CAB" | tr -d '\r' | awk 'toupper($1) ~ /^HTTP/ {c=$2} END{print c}')
TIPO=$(printf '%s\n' "$CAB" | tr -d '\r' | awk -F': ' 'tolower($1)=="content-type"{print $2}' | tail -1)
TAM=$(printf '%s\n' "$CAB" | tr -d '\r' | awk -F': ' 'tolower($1)=="content-length"{print $2}' | tail -1)
case "$COD" in
  2??) echo "PÚBLICO: origen $IP responde $COD (${TIPO:-sin tipo}, ${TAM:-?} bytes) para $URL"; exit 1 ;;
  "")  echo "ERROR: respuesta sin código de $IP"; exit 2 ;;
  *)   echo "privado: origen $IP responde $COD para $URL"; exit 0 ;;
esac
