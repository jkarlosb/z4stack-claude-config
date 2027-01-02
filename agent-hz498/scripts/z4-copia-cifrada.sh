#!/usr/bin/env bash
# z4-copia-cifrada.sh — sube a Drive, cifrada y en tubería, la salida de una orden de un servidor. No escribe la copia
# en ningún disco: servidor -> agent-hz498 (cifra en memoria) -> staging-hz499 (rclone) -> Drive. Skill: z4-copia-drive.
# Para copias con llaves o contraseñas: la unidad «Backups webs» la puede leer la cuenta de Akeeba, que está en varias webs.
# Uso: z4-copia-cifrada.sh <alias -root> <id carpeta de Drive> <subcarpeta> <nombre> <fichero con la orden en bash>
#   La orden corre como root en el servidor, con pipefail; su salida es la copia. Nombre en Drive: <nombre>.enc
# Clave: ~/.config/z4/copias-servidores.pass (600). Sin ella no se abre ninguna copia: Carlos guarda otra.
# Abrir: openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -pass file:<clave> -in <nombre>.enc -out <nombre>
# Salida 0 y «IGUAL» = subida entera (md5 del cifrado, aquí y en Drive). Otra cosa = NO vale, aunque haya fichero en Drive.
# Datos con fecha de borrado: nunca en una copia que dura más que ellos. Si la orden copia /root con tar, los tiene que excluir.
# (2-ene-2027: la primera copia de foros-hz470 se llevó las copias previas a 13 bajas de usuarios, que duran 7 días.)
CON_CADUCIDAD=(/root/z4-bajas-foros)
set -euo pipefail
principal() {
  [ $# -eq 5 ] || { echo "uso: $0 <alias-root> <id carpeta> <subcarpeta> <nombre> <fichero con la orden>" >&2; return 2; }
  local SRV=$1 CARPETA=$2 SUB=$3 NOMBRE=$4 ORDEN=$5 CLAVE=${CLAVE:-$HOME/.config/z4/copias-servidores.pass} T st d t0=$SECONDS
  [[ "$SRV" =~ ^[a-z0-9-]+-root$ && "$CARPETA" =~ ^[A-Za-z0-9_-]{15,}$ && "$SUB" =~ ^[0-9]{8}-[0-9]{4}-[a-z0-9-]+$ && "$NOMBRE" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || { echo "ERROR: datos no válidos" >&2; return 2; }
  [ -s "$ORDEN" ] && [ "$(stat -c %a "$CLAVE")" = 600 ] && [ "$(stat -c %s "$CLAVE")" -ge 32 ] || { echo "ERROR: falta la orden o la clave" >&2; return 2; }
  if grep -qE '(^|[^a-z-])tar ' "$ORDEN" && grep -qE '[[:space:]]/root([[:space:]/]|$)' "$ORDEN"; then
    for d in "${CON_CADUCIDAD[@]}"; do grep -qF -- "--exclude=$d " "$ORDEN" || { echo "ERROR: la orden copia /root y no excluye $d (datos con fecha de borrado)" >&2; return 2; }; done
  fi
  if rcl "lsf z4maint:$SUB" </dev/null 2>/dev/null | grep -qxF "$NOMBRE.enc"; then echo "ERROR: $NOMBRE.enc ya existe; no se pisa" >&2; return 1; fi
  T=$(mktemp -d); trap 'rm -rf "$T"' RETURN
  mkfifo "$T/a" "$T/b"
  (sha256sum < "$T/a" | cut -d' ' -f1 > "$T/sha") & local p1=$!
  (tee >(wc -c > "$T/bytes") < "$T/b" | md5sum | cut -d' ' -f1 > "$T/md5") & local p2=$!
  set +e
  { echo 'set -euo pipefail'; cat "$ORDEN"; } | origen "$SRV" | tee "$T/a" \
    | openssl enc -aes-256-cbc -pbkdf2 -iter 200000 -salt -pass "file:$CLAVE" | tee "$T/b" | rcl "rcat --drive-chunk-size 64M z4maint:$SUB/$NOMBRE.enc"
  st=("${PIPESTATUS[@]}"); wait "$p1" "$p2"; set -e
  [ "${st[*]:1}" = "0 0 0 0 0" ] || { echo "ERROR en $NOMBRE: salidas ${st[*]:1} (servidor, tee, cifrado, tee, Drive): NO vale" >&2; return 1; }
  d=$(rcl "md5sum z4maint:$SUB/$NOMBRE.enc" </dev/null | awk '{print $1}')
  [ -n "$d" ] && [ "$d" = "$(cat "$T/md5")" ] || { echo "ERROR en $NOMBRE: el md5 de Drive no coincide: NO vale" >&2; return 1; }
  echo "IGUAL $NOMBRE.enc | $(numfmt --to=iec "$(cat "$T/bytes")") | $((SECONDS-t0)) s | md5 cifrado $d | sha256 sin cifrar $(cat "$T/sha")"
}
origen() { ssh -o BatchMode=yes -o ServerAliveInterval=30 "$1" "sudo -n bash -s"; }
rcl() { ssh -o BatchMode=yes -o ServerAliveInterval=30 staging-hz499-root "sudo -n docker run -i --rm --log-driver none -v /z4/web/maintenance/rclone:/config/rclone rclone/rclone:1.58.1 $1 --drive-root-folder-id $CARPETA"; }
if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
