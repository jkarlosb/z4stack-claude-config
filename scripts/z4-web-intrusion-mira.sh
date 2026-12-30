#!/bin/bash
# z4-web-intrusion-mira.sh — SOLO LECTURA: señales de intrusión en un WordPress, numeradas una a una.
#
# Por qué (30-dic-2026, Corner Salud): dije «sin señales de intrusión» teniendo en el listado wp-config.php y .htaccess
# recién modificados, y no lo valoré. Aquí cada cosa dudosa sale como «DUDA n»: antes de decir «sin señales», la
# respuesta contesta todas, una por una (qué es y con qué lo he comprobado). «0 dudas» tampoco es «no han entrado».
#
# Uso, desde agent-hz498:   ssh <alias> 'bash -s -- <ruta de la web> [días, 7]' < z4-web-intrusion-mira.sh
#   SiteGround: ~/www/<dominio>/public_html. Necesita wp (wp-cli) en el servidor; sin él, se salta lo de WordPress.
# No imprime contenido de ficheros, contraseñas ni correos enteros. Usa stat y find; abre los PHP recientes solo para
# contar patrones (cambia su fecha de acceso: en un hackeo confirmado, antes, skill z4-incidente).
# No cubre: base de datos (contenido inyectado), registros de visitas, otros usuarios del servidor ni plugins de pago.
set -uo pipefail
shopt -s lastpipe   # los bucles tras una tubería cuentan aquí; SiteGround no tiene /dev/fd para <( )
WEB=${1:-}; DIAS=${2:-7}; N=0
[ -f "$WEB/wp-config.php" ] || { echo "No hay WordPress en: $WEB"; exit 2; }
case $DIAS in ''|*[!0-9]*) echo "Días: un número"; exit 2;; esac
cd "$WEB" || exit 2
export TZ=Europe/Madrid
duda() { N=$((N + 1)); echo "DUDA $N · $1"; }
fecha() { stat -c '%y' "$1" 2>/dev/null | cut -c1-16; }
# shellcheck disable=SC2016  # los $ son de PHP
RAROS='eval *\(|base64_decode *\(|gzinflate *\(|str_rot13 *\(|assert *\(|shell_exec *\(|passthru *\(|proc_open *\(|\$_(GET|POST|REQUEST|COOKIE) *\[[^]]*\] *\('

echo "### $(date '+%F %H:%M') · $WEB · últimos $DIAS días"
echo "== 1. Configuración modificada"
for f in wp-config.php .htaccess .user.ini php.ini index.php wp-login.php; do
  [ -f "$f" ] && [ -n "$(find "$f" -mtime "-$DIAS")" ] && duda "$f modificado el $(fecha "$f") ($(stat -c %s "$f") bytes)"
done
echo "== 2. PHP donde no debe haberlo (uploads, cache aparte)"
find wp-content/uploads -type f \( -iname '*.php*' -o -iname '*.phtml' -o -iname '*.phar' \) -size +60c -print0 2>/dev/null | head -z -n 40 |
  while IFS= read -r -d '' f; do duda "PHP en uploads: $f · $(fecha "$f") · $(stat -c %s "$f") bytes"; done
echo "== 3. Ficheros PHP sueltos en la raíz que no son de WordPress"
for f in *.php; do
  case $f in index.php|xmlrpc.php|wp-activate.php|wp-blog-header.php|wp-comments-post.php|wp-config.php|wp-config-sample.php|wp-cron.php|wp-links-opml.php|wp-load.php|wp-login.php|wp-mail.php|wp-settings.php|wp-signup.php|wp-trackback.php|'*.php') ;;
    *) duda "en la raíz: $f · $(fecha "$f")";; esac
done
echo "== 4. PHP cambiado en estos días, por carpeta"
find . -type f -name '*.php' -mtime "-$DIAS" -not -path './wp-content/cache/*' -not -path './wp-content/uploads/*' -not -name wp-config.php 2>/dev/null \
      | awk -F/ '{print ($2!="wp-content" && NF>2) ? $2 : (NF>4 ? $2"/"$3"/"$4 : $0)}' | sort | uniq -c | sort -rn | head -30 |
  while read -r n d; do duda "$n PHP cambiados en $d (¿una actualización conocida?)"; done
find . -type f -name '*.php' -mtime "-$DIAS" -not -path './wp-content/cache/*' -print0 2>/dev/null | head -z -n 3000 |
  while IFS= read -r -d '' f; do n=$(grep -c -E "$RAROS" "$f"); [ "$n" -gt 0 ] && duda "patrón de código oculto en fichero reciente: $f ($n líneas)"; done
echo "== 5. Lo que se carga siempre (mu-plugins y drop-ins)"
for f in wp-content/mu-plugins/*.php wp-content/*.php; do
  { [ -f "$f" ] && [ "$(stat -c %s "$f")" -gt 60 ]; } || continue
  case $f in
    */mu-plugins/*|*/object-cache.php|*/advanced-cache.php|*/db.php|*/sunrise.php|*/maintenance.php|*/php-error.php|*/fatal-error-handler.php) q="se carga siempre";;
    *) q="suelto en wp-content, no es de WordPress";;
  esac
  duda "$q: $f · $(fecha "$f") · $(stat -c %s "$f") bytes · $(grep -c -E "$RAROS" "$f") líneas con patrones raros"
done
if command -v wp >/dev/null; then
  W="wp --skip-plugins --skip-themes"
  echo "== 6. Administradores"
  [ -n "$($W user list --role=administrator --field=ID 2>/dev/null </dev/null)" ] || duda "wp-cli no da administradores: SIN MIRAR"
  $W user list --role=administrator --fields=ID,user_registered,user_email --format=csv 2>/dev/null </dev/null | tail -n +2 | tr -d '"' |
    while IFS=, read -r id alta correo; do duda "administrador $id, alta $alta, ${correo/#*@/*@}"; done
  echo "== 7. Ficheros de WordPress distintos de los originales"
  $W core verify-checksums 2>&1 </dev/null | grep -i '^Warning' | head -20 |
    while IFS= read -r l; do duda "núcleo: $l"; done
fi
if ! command -v wp >/dev/null; then duda "sin wp-cli: administradores y núcleo SIN MIRAR"; fi
echo "RESULTADO: $N dudas. Contéstalas todas antes de decir «sin señales»."
