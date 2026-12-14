#!/usr/bin/env bash
# z4-sg-disco.sh — mide y arregla el disco de una web en un hosting compartido (SiteGround).
# Se ejecuta EN la web, desde agent-hz498, con UNA sola conexión por sitio:
#   ssh <alias> 'bash -s' -- medir              < z4-sg-disco.sh   # solo lectura (por defecto)
#   ssh <alias> 'bash -s' -- arreglar --si [D]  < z4-sg-disco.sh   # cambia (D = días de logs que se guardan; 30)
# «arreglar» (14-dic-2026, causa del 96 % del Cloud: logs de Akeeba en DEBUG que no se borran nunca):
#   1) nivel de log de Akeeba a 2 (avisos) en todos los perfiles; deshacer: el mismo comando con 4;
#   2) borra los logs de Akeeba (akeeba.*.log / .log.php) de más de D días. Irreversible (son solo logs).
# Nunca toca copias (.jpa/.jNN/.zip/.sql), ni nada fuera de wp-content.
set -u
MODO="${1:-medir}"; SI="${2:-}"; DIAS="${3:-30}"
[[ "$DIAS" =~ ^[0-9]+$ ]] && (( DIAS >= 7 )) || { echo "ERROR: días inválidos ($DIAS); mínimo 7"; exit 2; }
case "$MODO" in medir) ;; arreglar) [[ "$SI" == "--si" ]] || { echo "ERROR: «arreglar» necesita --si"; exit 2; } ;; *) echo "uso: medir | arreglar --si [días]"; exit 2 ;; esac
H="$HOME/"
mb(){ awk '{s+=$1} END{printf "%.0f", s/1048576}'; }
echo "### $(date -u +%FT%TZ) $(whoami) modo=$MODO"
df -h "$H" 2>/dev/null | tail -1 | awk '{print "disco del Cloud: usado",$3,"de",$2,"("$5"), libre",$4}'
echo "### ocupación del sitio"; du -xsh "$H" 2>/dev/null | awk '{print "total",$1}'
for W in "$H"www/*/; do
  [ -L "${W%/}" ] && { echo "--- ${W%/} (enlace a $(readlink "${W%/}"))"; continue; }
  echo "--- $W"
  du -xh -d3 "$W" 2>/dev/null | sort -h | tail -8
  [ -d "$W/logs" ] && echo "logs de acceso: $(ls "$W/logs" | wc -l) ficheros, $(du -sh "$W/logs" | cut -f1)"
  P="$W/public_html"; [ -f "$P/wp-config.php" ] || continue
  LOGS=$(find "$P/wp-content" -maxdepth 6 -type f -regextype posix-extended -regex '.*/akeeba\.[A-Za-z0-9._-]*\.log(\.php)?' 2>/dev/null)
  N=$(printf '%s\n' "$LOGS" | grep -c .); T=$( [ "$N" -gt 0 ] && printf '%s\n' "$LOGS" | xargs -d '\n' stat -c %s | mb || echo 0)
  VIEJOS=$(find "$P/wp-content" -maxdepth 6 -type f -regextype posix-extended -regex '.*/akeeba\.[A-Za-z0-9._-]*\.log(\.php)?' -mtime +"$DIAS" 2>/dev/null)
  NV=$(printf '%s\n' "$VIEJOS" | grep -c .); TV=$( [ "$NV" -gt 0 ] && printf '%s\n' "$VIEJOS" | xargs -d '\n' stat -c %s | mb || echo 0)
  echo "logs de Akeeba: $N ficheros, ${T} MB; de más de $DIAS días: $NV, ${TV} MB"
  printf '%s\n' "$LOGS" | grep . | xargs -r -d '\n' dirname | sort | uniq -c | sed 's/^/  en /'
  wpx(){ wp --path="$P" --skip-themes --skip-plugins=wordfence "$@" 2>/dev/null; }
  if wpx plugin is-active akeebabackupwp; then
    for id in $(wpx akeeba profile list --format=csv | awk -F, 'NR>1{print $1}'); do
      echo "perfil $id: log_level=$(wpx akeeba option get akeeba.basic.log_level --profile="$id")"
    done
  else echo "Akeeba: no activo"; fi
  if [ "$MODO" = arreglar ]; then
    if wpx plugin is-active akeebabackupwp; then
      for id in $(wpx akeeba profile list --format=csv | awk -F, 'NR>1{print $1}'); do
        wpx akeeba option set akeeba.basic.log_level 2 --profile="$id" >/dev/null
        echo "ARREGLO perfil $id: log_level=$(wpx akeeba option get akeeba.basic.log_level --profile="$id")"
      done
    fi
    if [ "$NV" -gt 0 ]; then
      printf '%s\n' "$VIEJOS" | grep . | xargs -d '\n' rm -f --
      echo "ARREGLO borrados $NV logs de Akeeba (${TV} MB) de más de $DIAS días"
    fi
  fi
done
echo "### ficheros de más de 200 MB (posibles copias olvidadas)"
find "$H" -xdev -type f -size +200M -printf '%s %TY-%Tm-%Td %p\n' 2>/dev/null | sort -rn | head -15 | awk '{printf "%.1f GB %s %s\n",$1/2^30,$2,$3}'
[ "$MODO" = arreglar ] && { df -h "$H" 2>/dev/null | tail -1 | awk '{print "### después: disco del Cloud",$5,"libre",$4}'; }
exit 0
