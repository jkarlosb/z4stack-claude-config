#!/usr/bin/env bash
# z4-url-publica.sh — ¿se puede descargar desde fuera un fichero que debería ser privado?
# Pregunta SOLO al servidor de origen, saltándose la CDN (Cloudflare): curl --resolve a la IP del
# hosting y solo cabeceras (HEAD). Así la comprobación no deja el fichero en la caché de la CDN.
# (Carlos, 19-dic-2026: dos curl -I a través de Cloudflare dejaron en su caché una copia de la BD
#  de somoslievre; ya fuera de la web, la seguía sirviendo la caché.)
#
# Uso:  z4-url-publica.sh <url> <origen> [--stat-hecho]
#   <origen>: IP o nombre del servidor de la web (p. ej. c121554.sgvps.net en SiteGround, el HostName
#             de su alias en ~/.ssh/config), NUNCA el dominio de la web (resolvería a Cloudflare).
# Salida: código HTTP del origen y, si es 200, tipo y tamaño. Salida 0 = privado (no 2xx),
#         1 = PÚBLICO (2xx), 2 = error de uso o de conexión.
# Freno (Carlos, 30-dic-2026): una URL que el servidor EJECUTA (un .php u otro script, una carpeta o
#   una ruta sin extensión) no se pide sin --stat-hecho. Pedirla ejecuta el fichero, que puede ser
#   justo el sospechoso, y pisa su fecha de último acceso, que es una pista de quién lo usó y cuándo.
#   Primero `stat` del fichero en el servidor (CLAUDE.md global, sección I), y después --stat-hecho.
#   La portada (/) y los ficheros que solo se descargan (.sql, .zip, .log…) no lo necesitan.
#   (30-dic-2026: una petición a Search-Replace-DB/index.php de Corner Salud pisó su último acceso.)
# Para mirar si la CDN ya lo tiene en caché (sin llenarla si el origen ya da 403/404):
#   curl -4 -s -I <url> | grep -i cf-cache-status   (solo DESPUÉS de que el origen dé 403/404)
set -u
STAT=0; ARGS=()
for a in "$@"; do if [ "$a" = "--stat-hecho" ]; then STAT=1; else ARGS+=("$a"); fi; done
URL="${ARGS[0]:-}"; ORIGEN="${ARGS[1]:-}"
[[ "$URL" =~ ^https?://([^/:]+)(:([0-9]+))?(/.*)?$ ]] && [ -n "$ORIGEN" ] && [ "${#ARGS[@]}" -eq 2 ] || {
  echo "uso: z4-url-publica.sh <url> <IP o nombre del servidor de origen> [--stat-hecho]"; exit 2; }
HOST="${BASH_REMATCH[1]}"
RUTA="${BASH_REMATCH[4]:-/}"; RUTA="${RUTA%%\?*}"; RUTA="${RUTA%%#*}"; RUTA="${RUTA,,}"
ULTIMO="${RUTA##*/}"; MOTIVO=""
if [[ "$RUTA" =~ \.(php[0-9]?|phtml|phar|cgi|pl|py|sh|asp|aspx|jsp)(/|$) ]]; then MOTIVO="es un script (.${BASH_REMATCH[1]})"
elif [ "$RUTA" != "/" ] && [ -z "$ULTIMO" ]; then MOTIVO="es una carpeta"
elif [ "$RUTA" != "/" ] && [[ "$ULTIMO" != *.* ]]; then MOTIVO="no tiene extensión (carpeta o ruta de la web)"
fi
if [ -n "$MOTIVO" ] && [ "$STAT" -eq 0 ]; then
  echo "ALTO: no pido $URL: $MOTIVO y el servidor la ejecuta al pedirla (pisa su fecha de último acceso)."
  echo "      Haz antes stat del fichero en el servidor y repite con --stat-hecho al final."
  exit 2
fi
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
