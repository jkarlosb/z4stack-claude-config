#!/bin/bash
# z4-backup-cerebro.sh — Z4: copia diaria de agent-hz498 a Drive con restic (Carlos, 20-dic-2026: «una copia completa a
# la semana y las diarias incrementales»; restic lo hace mejor: cada día sube solo los trozos nuevos y cada copia se
# restaura sola, sin cadena). Sustituye a la versión de tar + age del 10-dic (historial de git), que nunca se instaló.
# Uso (como root, por cron):
#   z4-backup-cerebro.sh                 copia, comprueba, aplica la retención y, los domingos, poda y revisa el repo
#   z4-backup-cerebro.sh --init          crea el repo de restic en Drive (una sola vez, lo lanza el instalador)
#   z4-backup-cerebro.sh --prueba        lista lo que se copiaría (restic --dry-run): no sube nada
#   z4-backup-cerebro.sh --aviso-prueba  lanza el aviso de fallo, para probar el canal
#   z4-backup-cerebro.sh --comprueba     restaura unos ficheros de la última copia en una carpeta temporal y los compara
# Configuración en /etc/z4-backup-cerebro/ (root, 700; la escribe z4-instala-backup-cerebro.sh):
#   restic.pass   contraseña del repo (600); copia en el gestor de contraseñas de Carlos. Sin ella no se restaura nada.
#   drive.json    llave de la cuenta de servicio propia de esta copia (600)
#   rclone.conf   remoto z4cerebro: unidad «backups admin», carpeta de la copia (600)
#   config        opcional: variables de abajo que se quieran cambiar (formato bash), p. ej. MAX_NUEVO y MAX_TOTAL
# Retención: 7 diarias, 4 semanales, 6 mensuales y 1 anual. restic la aplica por copias que existen: si dejan de
# hacerse, no se borra ninguna.
# No guarda llaves privadas (SSH del host, login de Claude, .env, tokens): se rehacen en el alta.
# Restaurar (en cualquier máquina con restic y rclone, la llave de la cuenta y la contraseña):
#   restic -r rclone:z4cerebro:restic snapshots ; restic -r rclone:z4cerebro:restic restore latest --target <carpeta vacía>
# Deshacer: rm /etc/cron.d/z4-backup-cerebro (las copias en Drive se quedan).
set -Eeuo pipefail
umask 077

DIR=${Z4_BACKUP_DIR:-/etc/z4-backup-cerebro}
USUARIO=agent
REPO_GIT=/home/agent/claude-config
RUTAS=(/home/agent/.claude /home/agent/work /home/telegram_agent
       /etc/ssh /etc/sudoers.d /etc/claude-code /etc/systemd/system /etc/cron.d
       /usr/local/sbin /usr/local/bin /usr/local/lib)
EXCLUYE=(/home/agent/.claude/plugins /home/agent/.claude/cache /home/agent/.claude/shell-snapshots
         /home/agent/.claude/sessions    # llaves de las sesiones vivas
         /home/telegram_agent/.claude/plugins /home/telegram_agent/.claude/cache /home/telegram_agent/.claude/sessions
         '/home/agent/work/**/copia'     # copias de webs: su sitio es Drive, no esta copia
         '**/.credentials*' '**/.env' '/etc/ssh/ssh_host_*_key')
RETENCION=(--keep-daily 7 --keep-weekly 4 --keep-monthly 6 --keep-yearly 1)
# Agrupar las copias solo por host (22-dic-2026): restic agrupa por defecto por host y rutas, y la ruta del bundle de
# claude-config (mktemp) cambia cada día, así que cada copia era un grupo distinto: no encontraba la anterior (releía
# todo), la retención no borraba ninguna y la medida de tamaño leía la primera copia, no la última.
GRUPO=(--group-by host)
FICHA=20261214-1900-cerebro-aviso        # aviso en el General del grupo del equipo, como z4-cerebro-aviso
BANDEJA=/srv/z4-bandeja
# Tamaño (Carlos, 20-dic-2026, vía A): aviso solo si una copia añade más de MAX_NUEVO o el repo pasa de MAX_TOTAL
# (bytes guardados en Drive, ya comprimidos). La primera copia, entera, guardó 1,2 GiB.
MAX_NUEVO=$((500 * 1024 * 1024))
MAX_TOTAL=$((10 * 1024 * 1024 * 1024))

avisa() {
  logger -t z4-backup-cerebro -p user.err -- "$1" || true
  echo "$1" >&2
  local f
  f="$BANDEJA/$FICHA-backup-$(date +%Y%m%d-%H%M%S).md"
  if (umask 002; printf '%s\n' "$1" > "$f") && chgrp z4bandeja "$f" && chmod 664 "$f" &&
     runuser -u tg_puerta -- /usr/local/bin/z4-telegram-enviar "$FICHA" "$f" >/dev/null; then
    :
  else
    logger -t z4-backup-cerebro -p user.err -- "el aviso por Telegram también ha fallado"
  fi
}

rs() { restic --password-file "$DIR/restic.pass" -r rclone:z4cerebro:restic -o rclone.program=rclone "$@"; }

# Prueba de restauración (una copia no cuenta hasta haberla restaurado): saca de la última copia unos ficheros que
# cambian poco, los compara con los del servidor y borra la carpeta temporal. Un fichero cambiado desde la copia sale
# como «distinto»: es normal en pendientes o estado, no en /etc/claude-code.
comprueba() {
  local f n=0 distintos=0   # d, global: la usa el trap EXIT, que corre al salir del script
  rs snapshots --latest 3
  d=$(mktemp -d /var/tmp/z4-restaura.XXXXXX)
  trap 'rm -rf "$d"' EXIT
  rs restore latest --target "$d" --include /etc/claude-code --include /home/agent/.claude/CLAUDE.md \
    --include /home/agent/work/CLAUDE.md --include /home/agent/work/.claude
  while IFS= read -r -d '' f; do
    n=$((n + 1))
    if ! cmp -s "$f" "${f#"$d"}"; then distintos=$((distintos + 1)); echo "  distinto: ${f#"$d"}"; fi
  done < <(find "$d" -type f -print0)
  echo "Restaurados $n ficheros; iguales al servidor: $((n - distintos)); distintos: $distintos."
  [ "$n" -gt 0 ]
  rs stats --mode raw-data | tail -n 4
}

principal() {
  local modo=${1:-}
  # shellcheck source=/dev/null
  [ -f "$DIR/config" ] && . "$DIR/config"
  export RCLONE_CONFIG=$DIR/rclone.conf

  if [ "$modo" = --aviso-prueba ]; then
    avisa "PRUEBA de aviso de la copia de seguridad de $(hostname): si lees esto, el canal funciona."
    exit 0
  fi
  case $modo in ''|--prueba|--init|--comprueba) ;; *) sed -n '5,10p' "$0" | sed 's/^# *//' >&2; exit 2 ;; esac
  [ "$(id -u)" -eq 0 ] || { echo "Hay que lanzarlo como root." >&2; exit 2; }
  [ -s "$DIR/restic.pass" ] && [ -s "$DIR/rclone.conf" ] || { echo "Falta la configuración en $DIR." >&2; exit 2; }

  if [ "$modo" = --init ]; then rs init; exit 0; fi
  if [ "$modo" = --comprueba ]; then comprueba; exit 0; fi

  trap 'avisa "FALLO de la copia de seguridad de $(hostname), línea $LINENO. Detalle: journalctl -t z4-backup-cerebro"' ERR
  exec 9>/run/z4-backup-cerebro.lock
  flock -n 9 || { avisa "Copia de seguridad de $(hostname): ya hay otra en marcha."; exit 1; }

  # t, global (no local): la usa el trap EXIT, que corre cuando principal ya ha terminado
  t=$(mktemp -d /var/tmp/z4-backup-cerebro.XXXXXX)
  trap 'rm -rf "$t"' EXIT
  # Historial completo de claude-config (también sirve frente a un force push)
  runuser -u "$USUARIO" -- git -C "$REPO_GIT" bundle create - --all > "$t/claude-config.bundle"
  [ -s "$t/claude-config.bundle" ]

  local excl=() e rutas=() r
  for e in "${EXCLUYE[@]}"; do excl+=(--exclude "$e"); done
  for r in "${RUTAS[@]}"; do [ -e "$r" ] && rutas+=("$r"); done
  if [ "$modo" = --prueba ]; then
    rs backup --dry-run -v "${excl[@]}" "${rutas[@]}" "$t/claude-config.bundle"
    exit 0
  fi

  # restic devuelve 3 si no pudo leer algún fichero (p. ej. uno que desaparece mientras lee): la copia vale, se avisa.
  local rc=0
  rs backup "${GRUPO[@]}" --host "$(hostname)" --tag diaria "${excl[@]}" "${rutas[@]}" "$t/claude-config.bundle" \
    > "$t/salida" 2>&1 || rc=$?
  tail -n 5 "$t/salida" | logger -t z4-backup-cerebro
  if [ "$rc" -eq 3 ]; then
    avisa "Copia de $(hostname) hecha, pero no pudo leer algún fichero. Detalle: journalctl -t z4-backup-cerebro"
  elif [ "$rc" -ne 0 ]; then
    false
  fi

  rs forget "${GRUPO[@]}" --host "$(hostname)" "${RETENCION[@]}" | tail -n 3 | logger -t z4-backup-cerebro
  if [ "$(date +%u)" = 7 ]; then   # domingo: borrar lo que ya no usa ninguna copia y revisar el 5 % de los datos
    rs prune | tail -n 3 | logger -t z4-backup-cerebro
    rs check --read-data-subset=5% | tail -n 3 | logger -t z4-backup-cerebro
  fi
  vigila_tamano
  logger -t z4-backup-cerebro -- "OK copia de $(hostname)"
}

mib() { echo "$(( $1 / 1024 / 1024 )) MiB"; }

# Mide lo que ha añadido la última copia y lo que ocupa el repo; avisa solo si se sale de lo normal o no puede medir.
vigila_tamano() {
  local nuevo total
  nuevo=$(rs snapshots --host "$(hostname)" --json | jq -r 'max_by(.time).summary.data_added_packed // empty') || nuevo=
  total=$(rs stats --mode raw-data --json | jq -r '.total_size // empty') || total=
  if ! [[ $nuevo =~ ^[0-9]+$ && $total =~ ^[0-9]+$ ]]; then
    avisa "Copia de $(hostname) hecha, pero no he podido medir su tamaño. Detalle: journalctl -t z4-backup-cerebro"
    return 0
  fi
  logger -t z4-backup-cerebro -- "Tamaño: esta copia añade $(mib "$nuevo"); el repo ocupa $(mib "$total")"
  if [ "$nuevo" -gt "$MAX_NUEVO" ] || [ "$total" -gt "$MAX_TOTAL" ]; then
    avisa "Copia de $(hostname): tamaño fuera de lo normal. Esta copia añade $(mib "$nuevo") (aviso a partir de $(mib "$MAX_NUEVO")) y el repo ocupa $(mib "$total") en Drive (aviso a partir de $(mib "$MAX_TOTAL")). Hay que mirar qué ha crecido."
  fi
}

# Solo se ejecuta si se lanza, no si se carga con «source» (para probar las funciones)
if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
