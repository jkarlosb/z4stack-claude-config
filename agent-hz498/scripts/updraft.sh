set -u
date -u "+%F %T UTC"
declare -A visto
for d in "$HOME"/www/*/public_html/wp-content/updraft; do
  [ -d "$d" ] || continue
  r=$(readlink -f "$d")
  [ -n "${visto[$r]:-}" ] && { echo "MISMA $d = ${visto[$r]}"; continue; }
  dom=$(echo "$d" | sed 's#.*/www/##;s#/public_html.*##')
  visto[$r]=$dom
  n=$(find "$r" -maxdepth 1 -type f \( -name '*.gz' -o -name '*.zip' \) | wc -l)
  [ "$n" -eq 0 ] && { echo "VACIA $dom"; continue; }
  t="$HOME/z4-updraft-$dom-20261216"
  [ -e "$t" ] && { echo "YA EXISTE $t"; continue; }
  a=$(du -sb "$r" | cut -f1); c=$(find "$r" | wc -l)
  ej=$(find "$r" -maxdepth 1 -name '*-db.gz' | head -1 | xargs -r basename)
  if ! mv -- "$r" "$t"; then echo "FALLO $dom"; continue; fi
  chmod 700 "$t"
  b=$(du -sb "$t" | cut -f1); e=$(find "$t" | wc -l)
  [ -e "$r" ] && echo "AVISO $r sigue existiendo"
  echo "MOVIDA $dom bytes=$a/$b entradas=$c/$e ejemplo=$ej"
done
