#!/usr/bin/env bash
# z4-copia-tuberia.sh — copia una web de SiteGround a Drive sin escribir ni en su hosting ni en nuestros
# servidores: SiteGround -> agent-hz498 (solo pasa) -> staging-hz499 (rclone) -> Drive.
# Para webs sin sitio en su hosting (Artesanía Arabar, Carlos, 31-dic-2026). Skill: z4-copia-drive.
# Uso: z4-copia-tuberia.sh <usuario> <c121554|c1102582> <dominio> <id carpeta de Drive> <subcarpeta> <cert root-staging> [--prueba]
#   --prueba: solo wp-includes, para probar el camino entero con un fichero pequeño.
# Salida 0 = md5 iguales y copia leída entera; otra cosa = NO vale, aunque haya un fichero en Drive.
set -euo pipefail
[ $# -ge 6 ] || { echo "uso: $0 <usuario> <cloud> <dominio> <id carpeta> <subcarpeta> <cert root-staging> [--prueba]" >&2; exit 2; }
U=$1; H=$2; WEB=$3; CARPETA=$4; SUB=$5; CERTR=$6; PRUEBA=${7:-}
[[ "$U" =~ ^u[0-9]+-[a-z0-9]+$ ]] && [[ "$H" =~ ^(c121554|c1102582)$ ]] && [[ "$WEB" =~ ^[a-z0-9.-]+$ ]] && [[ "$CARPETA" =~ ^[A-Za-z0-9_-]{15,}$ ]] && [[ "$SUB" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || { echo "ERROR: datos no válidos" >&2; exit 2; }
CERT=${CERT:-$HOME/.ssh/z4-siteground-ca-cert.pub}
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
for c in "$CERT" "$CERTR"; do
  hasta=$(ssh-keygen -Lf "$c" | sed -n 's/.*Valid: from .* to //p')
  [ -n "$hasta" ] && [ "$(date -d "$hasta" +%s)" -gt $(( $(date +%s) + 600 )) ] || { echo "ERROR: certificado caducado o a punto: $c ($hasta)" >&2; exit 1; }
done
sg() { ssh -F /dev/null -p 18765 -i "$HOME/.ssh/z4-siteground-ca" -o CertificateFile="$CERT" -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 -o ServerAliveInterval=30 "$U@$H.sgvps.net" "$@"; }
rcl() { ssh -o BatchMode=yes -o "CertificateFile=$CERTR" -o ServerAliveInterval=30 staging-hz499-root "sudo -n docker run -i --rm --log-driver none -v /z4/web/maintenance/rclone:/config/rclone rclone/rclone:1.58.1 $1 --drive-root-folder-id $CARPETA"; }

LISTA=$(rcl 'lsf --dirs-only z4maint:' </dev/null) || { echo "ERROR: no leo la carpeta de Drive" >&2; exit 1; }
if grep -qxF "$SUB/" <<<"$LISTA"; then echo "ERROR: ya existe $SUB; no se pisa" >&2; exit 1; fi

pasa() { # $1 nombre en Drive, $2 orden en el hosting, $3 lector que comprueba el contenido
  local nombre=$1 st
  rm -f "$T"/md5 "$T"/lee
  set +e
  sg "$2" </dev/null | tee >(md5sum | cut -d' ' -f1 > "$T/md5") >(eval "$3" > "$T/lee" 2>&1) | rcl "rcat z4maint:$SUB/$nombre"
  st=("${PIPESTATUS[@]}")
  set -e
  for _ in $(seq 1 60); do [ -s "$T/md5" ] && [ -s "$T/lee" ] && break; sleep 1; done
  [ "${st[0]}" = 0 ] && [ "${st[1]}" = 0 ] && [ "${st[2]}" = 0 ] || { echo "ERROR en $nombre: salidas ${st[*]} (hosting, tee, Drive): NO vale" >&2; return 1; }
  local d; d=$(rcl "md5sum z4maint:$SUB/$nombre" </dev/null | awk '{print $1}')
  [ -n "$d" ] && [ "$d" = "$(cat "$T/md5")" ] || { echo "ERROR en $nombre: el md5 de Drive no coincide: NO vale" >&2; return 1; }
  echo "$d  $nombre" >> "$T/MD5SUMS"
  echo "IGUAL: $nombre · $d · contenido: $(tail -1 "$T/lee")"
}
R="\$HOME/www/$WEB/public_html"
if [ "$PRUEBA" = --prueba ]; then
  esperados=$(sg "find $R/wp-includes | wc -l" </dev/null)
  pasa prueba.tgz "tar czf - -C $R wp-includes" 'tar tz | wc -l'
  [ "$(tail -1 "$T/lee")" = "$esperados" ] || { echo "ERROR: $(tail -1 "$T/lee") elementos y esperaba $esperados" >&2; exit 1; }
  echo "PRUEBA BIEN: $esperados elementos. Borrar $SUB en Drive"; exit 0
fi
pasa "$WEB-bd.sql.gz" "set -o pipefail; cd $R && wp db export - --single-transaction --quick --skip-plugins --skip-themes 2>/dev/null | gzip" 'gunzip | tail -1 | grep -o "Dump completed.*" || echo INCOMPLETO'
if grep -q INCOMPLETO "$T/lee"; then echo "ERROR: el volcado no llega al final: NO vale" >&2; exit 1; fi
esperados=$(sg "find $R | wc -l" </dev/null)
# tar sale con 1 si un fichero cambia mientras se lee: se acepta y se dice
pasa "$WEB-public_html.tgz" "tar czf - -C $R/.. public_html; r=\$?; [ \$r -le 1 ] && exit 0; exit \$r" 'tar tz | wc -l'
leidos=$(tail -1 "$T/lee"); dif=$(( leidos > esperados ? leidos - esperados : esperados - leidos ))
[ "$dif" -le 50 ] || { echo "ERROR: $leidos elementos y esperaba $esperados: NO vale" >&2; exit 1; }
rcl "rcat z4maint:$SUB/MD5SUMS" < "$T/MD5SUMS"
echo "HECHO: $leidos elementos (en la web, $esperados). Sin probar a restaurar."
