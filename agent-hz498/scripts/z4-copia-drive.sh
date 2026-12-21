#!/usr/bin/env bash
# z4-copia-drive.sh — sube a Drive ficheros de una copia que están en agent-hz498, pasando por
# staging-hz499 (z4-drive.sh), compara los md5 de Drive con los originales y borra lo de staging.
# Skill: z4-copia-drive. Sale de la subida de alavelayachting.com (Carlos, 21-dic-2026).
#
# Uso: z4-copia-drive.sh <id carpeta de Drive> <nombre de la subcarpeta> <certificado root-staging> <fichero>...
#   Solo ficheros sueltos (una carpeta, antes en .tgz). No pisa: si la subcarpeta ya existe en Drive, para.
# Salida: 0 = subidos y md5 iguales; otra cosa = NO dar la copia por hecha.
set -euo pipefail
[ $# -ge 4 ] || { echo "uso: z4-copia-drive.sh <id carpeta> <subcarpeta> <certificado> <fichero>..." >&2; exit 2; }
CARPETA=$1; NOMBRE=$2; CERT=$(realpath -e -- "$3"); shift 3
[[ "$CARPETA" =~ ^[A-Za-z0-9_-]{15,}$ ]] || { echo "ERROR: el id de la carpeta no es válido" >&2; exit 2; }
[[ "$NOMBRE" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || { echo "ERROR: subcarpeta solo con letras, números, punto y guion" >&2; exit 2; }
IMG=rclone/rclone:1.58.1   # la misma que usa z4-drive.sh
SRV=staging-hz499
TMP=/home/agent/z4-copia-drive-$(date +%Y%m%d-%H%M%S)-$$
ROOT=(ssh -o BatchMode=yes -o "CertificateFile=$CERT" "$SRV-root")
LECT=(ssh -o BatchMode=yes "$SRV")
FICHEROS=(); REMOTOS=(); TOTAL=0
for f in "$@"; do
  [ -f "$f" ] || { echo "ERROR: no es un fichero: $f" >&2; exit 2; }
  b=$(basename -- "$f")
  [[ "$b" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || { echo "ERROR: nombre con espacios o símbolos: $b" >&2; exit 2; }
  [[ " ${REMOTOS[*]} " != *" $TMP/$b "* ]] || { echo "ERROR: dos ficheros se llaman igual: $b" >&2; exit 2; }
  FICHEROS+=("$f"); REMOTOS+=("$TMP/$b"); TOTAL=$((TOTAL + $(stat -c %s -- "$f")))
done
# Con un solo fichero, z4-drive.sh -n le pone ese nombre al fichero en vez de crear la carpeta.
if [ ${#FICHEROS[@]} -eq 1 ]; then echo "ERROR: hacen falta dos ficheros o más (la copia y sus huellas)" >&2; exit 2; fi
rcl() { "${ROOT[@]}" "sudo -n docker run --rm -v /z4/web/maintenance/rclone:/config/rclone $IMG $1 --drive-root-folder-id $CARPETA"; }

"${ROOT[@]}" 'sudo -n true' || { echo "ERROR: el certificado no vale (¿caducado?)" >&2; exit 1; }
LISTA=$(rcl 'lsf --dirs-only z4maint:') || { echo "ERROR: no se puede leer la carpeta de Drive (¿mantenimientos@ es Editor?)" >&2; exit 1; }
if grep -qxF "$NOMBRE/" <<<"$LISTA"; then echo "ERROR: ya existe $NOMBRE en esa carpeta; no se pisa" >&2; exit 1; fi
LIBRE=$("${LECT[@]}" 'df -B1 --output=avail /home | tail -n1')
[ "$LIBRE" -gt $((TOTAL * 2)) ] || { echo "ERROR: poco espacio en $SRV" >&2; exit 1; }

limpia() { "${LECT[@]}" "rm -f ${REMOTOS[*]}; rmdir $TMP" && echo "staging limpio" || echo "OJO: revisar $SRV:$TMP" >&2; }
"${LECT[@]}" "umask 077; mkdir $TMP"
trap limpia EXIT
scp -q -o BatchMode=yes -- "${FICHEROS[@]}" "$SRV:$TMP/"
"${ROOT[@]}" "sudo -n /z4/web/maintenance/z4-drive.sh -y -n $NOMBRE -c $CARPETA ${REMOTOS[*]}"

LOCAL=$(md5sum -- "${FICHEROS[@]}" | sed -E 's#  .*/#  #' | sort -k2)
DRIVE=$(rcl "md5sum z4maint:$NOMBRE" | sort -k2)
echo "$DRIVE"
[ "$LOCAL" = "$DRIVE" ] || { echo "ERROR: los md5 de Drive NO coinciden con los originales" >&2; diff <(echo "$LOCAL") <(echo "$DRIVE") >&2 || true; exit 1; }
echo "IGUAL: ${#FICHEROS[@]} ficheros en Drive con el mismo md5"
