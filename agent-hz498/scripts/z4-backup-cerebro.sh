#!/bin/bash
# z4-backup-cerebro.sh — Z4 (10-dic-2026): copia diaria cifrada del cerebro de Claude a Drive, con rotación.
# Uso (como root, por cron):
#   z4-backup-cerebro.sh                 copia, cifra, sube, comprueba y rota
#   z4-backup-cerebro.sh --prueba        copia y cifra, pero no sube ni rota; deja el fichero y dice dónde
#   z4-backup-cerebro.sh --aviso-prueba  lanza el aviso de fallo, para probar el canal
# Configuración en /etc/z4-backup-cerebro/ (root, 700):
#   config             variables de abajo que se quieran cambiar (formato bash)
#   destinatarios.txt  clave pública de age; la privada vive en el Mac de Carlos, no aquí
#   rclone.conf        remoto de Drive con la cuenta de servicio propia de este backup (600)
# Guarda 7 diarias, 4 semanales (domingo), 6 mensuales (día 1) y 1 anual (1 de enero).
# Rota por número de copias, no por fecha: si las copias dejan de hacerse, no se borra ninguna.
# No guarda llaves SSH, el login de Claude ni tokens: se rehacen en el alta.
# Restaurar (en el Mac): age -d -i <clave privada> FICHERO | tar --zstd -xf - -C <carpeta vacía>
# Deshacer: rm /etc/cron.d/z4-backup-cerebro
set -euo pipefail
umask 077

DIR=${Z4_BACKUP_DIR:-/etc/z4-backup-cerebro}
REMOTO="z4cerebro:"                      # remoto de rclone (su root_folder_id es la carpeta de Drive)
USUARIO=agent
REPO=/home/agent/claude-config
RUTAS=(home/agent/.claude home/agent/work)   # relativas a /
EXCLUYE=(home/agent/.claude/plugins home/agent/.claude/cache home/agent/.claude/shell-snapshots
         home/agent/.claude/sessions 'home/agent/.claude/.credentials*')   # sessions: llaves de las sesiones vivas
GUARDA_DIARIO=7; GUARDA_SEMANAL=4; GUARDA_MENSUAL=6; GUARDA_ANUAL=1
MINIMO_BYTES=1000000                     # una copia más pequeña que esto es un fallo
AVISO=""                                 # orden que recibe el texto del aviso como primer argumento
TMPBASE=/var/tmp

# Imprime, de los nombres que recibe por la entrada (uno por línea), los que sobran si se guardan los $1
# más nuevos. Los nombres empiezan por la fecha, así que el orden alfabético es el cronológico.
sobrantes() {
  local n=$1
  sort | head -n "-$n"
}

avisa() {
  logger -t z4-backup-cerebro -p user.err -- "$1" || true
  echo "$1" >&2
  if [ -n "$AVISO" ]; then "$AVISO" "$1" || logger -t z4-backup-cerebro -p user.err -- "el aviso también ha fallado"; fi
}

rc() { rclone --config "$DIR/rclone.conf" "$@"; }

rota() {  # rota <carpeta> <cuántas se guardan>
  local carpeta=$1 n=$2 f
  rc lsf --files-only --include '*-cerebro-*.tar.zst.age' "$REMOTO$carpeta" | sobrantes "$n" |
    while IFS= read -r f; do
      rc deletefile "$REMOTO$carpeta/$f"
      logger -t z4-backup-cerebro -- "rotación: borrado $carpeta/$f"
    done
}

principal() {
  local modo=${1:-}
  # shellcheck source=/dev/null
  [ -f "$DIR/config" ] && . "$DIR/config"

  if [ "$modo" = --aviso-prueba ]; then
    avisa "PRUEBA de aviso de z4-backup-cerebro en $(hostname): si lees esto, el canal funciona."
    exit 0
  fi
  case $modo in ''|--prueba) ;; *) sed -n '3,6p' "$0" | sed 's/^# *//' >&2; exit 2 ;; esac
  [ "$(id -u)" -eq 0 ] || { echo "Hay que lanzarlo como root." >&2; exit 2; }

  trap 'avisa "FALLO de z4-backup-cerebro en $(hostname), línea $LINENO. Detalle: journalctl -t z4-backup-cerebro"' ERR
  exec 9>/run/z4-backup-cerebro.lock
  flock -n 9 || { avisa "z4-backup-cerebro: ya hay otra copia en marcha en $(hostname)"; exit 1; }

  [ -s "$DIR/destinatarios.txt" ]
  local t nombre fichero bytes
  t=$(mktemp -d "$TMPBASE/z4-backup-cerebro.XXXXXX")
  if [ "$modo" != --prueba ]; then trap 'rm -rf "$t"' EXIT; fi

  # 1. Historial completo de claude-config (también sirve frente a un force push)
  mkdir "$t/extra"
  runuser -u "$USUARIO" -- git -C "$REPO" bundle create - --all > "$t/extra/claude-config.bundle"
  [ -s "$t/extra/claude-config.bundle" ]

  # 2. Empaquetar y cifrar. tar devuelve 1 si un fichero cambia mientras lo lee (los chats abiertos): vale.
  nombre="$(date +%Y%m%d-%H%M)-cerebro-$(hostname).tar.zst.age"
  fichero="$t/$nombre"
  local excl=() e
  for e in "${EXCLUYE[@]}"; do excl+=(--exclude="$e"); done
  { tar --zstd -cf - "${excl[@]}" -C / "${RUTAS[@]}" -C "$t" extra || [ $? -eq 1 ]; } |
    age -R "$DIR/destinatarios.txt" -o "$fichero"
  bytes=$(stat -c %s "$fichero")
  [ "$bytes" -ge "$MINIMO_BYTES" ]

  if [ "$modo" = --prueba ]; then
    echo "Prueba: $fichero ($bytes bytes). No se ha subido ni rotado nada. Bórralo al terminar: rm -rf $t"
    exit 0
  fi

  # 3. Subir y comprobar (rclone check compara el MD5 con el de Drive)
  rc copyto "$fichero" "${REMOTO}diario/$nombre"
  rc check "$t" "${REMOTO}diario" --include "$nombre" --one-way

  # 4. Copias de largo plazo (copia dentro de Drive, sin volver a subir)
  if [ "$(date +%u)" = 7 ];    then rc copyto "${REMOTO}diario/$nombre" "${REMOTO}semanal/$nombre"; fi
  if [ "$(date +%d)" = 01 ];   then rc copyto "${REMOTO}diario/$nombre" "${REMOTO}mensual/$nombre"; fi
  if [ "$(date +%m%d)" = 0101 ]; then rc copyto "${REMOTO}diario/$nombre" "${REMOTO}anual/$nombre"; fi

  # 5. Rotación
  rota diario "$GUARDA_DIARIO"
  rota semanal "$GUARDA_SEMANAL"
  rota mensual "$GUARDA_MENSUAL"
  rota anual "$GUARDA_ANUAL"

  logger -t z4-backup-cerebro -- "OK $nombre ($bytes bytes)"
}

# Solo se ejecuta si se lanza, no si se carga con «source» (para probar las funciones)
if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
