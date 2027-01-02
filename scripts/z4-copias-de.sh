#!/usr/bin/env bash
# z4-copias-de.sh — qué copias hay en Drive de una web o de un servidor, antes de decir que no tiene.
# Por qué (2-ene-2027): dije a Carlos que no había copias de resources-hz458 ni de foros-hz470. Busqué por su nombre de
# hoy, y están en «hz401» (su nombre antiguo) y «matriculas». Lo decía nuestra documentación, que tampoco miré.
# Por eso no busca solo el nombre: saca también lo que dicen nuestros ficheros y TODAS las carpetas de la unidad.
# Uso: z4-copias-de.sh <web o servidor> [otro nombre…]     Solo lee ficheros de agent-hz498.
# Límite: el inventario es de la fecha que sale; lo de después se busca en Drive (search_files). Una copia que nadie
# documentó y con un nombre que no dice nada solo se ve mirando las carpetas.
set -euo pipefail
W=${Z4_WORK:-$HOME/work}; INV=${Z4_INV:-$W/agent-hz498/20261216-drive-backups/inv.tsv}
[ $# -ge 1 ] || { echo "uso: $0 <web o servidor> [otro nombre…]" >&2; exit 2; }
[ -s "$INV" ] || { echo "ERROR: no está el inventario $INV" >&2; exit 1; }
echo "Inventario de Drive del $(date -r "$INV" +%d-%m-%Y)"
for n in "$@"; do
  [[ "$n" =~ ^[A-Za-z0-9][A-Za-z0-9._-]{2,}$ ]] || { echo "ERROR: nombre no válido: $n" >&2; exit 2; }
  corto=${n%-hz[0-9]*}; corto=${corto%.*}
  echo; echo "== $n: carpetas y ficheros de Drive con «$corto»"
  awk -F'\t' -v b="${corto,,}" 'NR>1 && index(tolower($1"/"$2"/"$3),b){k=$1"/"$2;n[k]++;s[k]+=$4;if($6>m[k])m[k]=$6} END{for(k in n){printf "%s\t%d ficheros\t%.1f GB\túltimo %s\n",k,n[k],s[k]/1e9,m[k];h=1} if(!h)print "ninguna con ese nombre: mira lo de abajo"}' "$INV" | sort
  echo "== $n: lo que dicen nuestros ficheros sobre sus copias"
  { [ -d "$W/$n" ] && grep -rhiE --include='*.md' "copias?|backups?" "$W/$n" || true
    grep -rhiF --include='*.md' -e "$n" "$W/.claude" "$W/fichas/.claude" | grep -iE "copias?|backups?" || true; } \
    | grep -iE "drive|backups webs|hz40[0-9]" | sort -u \
    | awk 'NR<=25{print "- " substr($0,1,900)} END{if(NR>25)print "… y " NR-25 " líneas más";if(!NR)print "nada"}'
done
echo; echo "== Todas las carpetas de la unidad (¿alguna es suya con un nombre antiguo?)"
awk -F'\t' 'NR>1{s[$1]+=$4;if($6>m[$1])m[$1]=$6} END{for(k in s)printf "%s (%s)\n",k,m[k]}' "$INV" | sort -f | paste -sd';' | sed 's/;/; /g'
