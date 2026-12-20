#!/bin/bash
# z4-instala-backup-cerebro.sh — instala en agent-hz498 la copia diaria con restic a Drive (Carlos, 20-dic-2026).
# Destino: unidad compartida «backups admin», carpeta de la copia (IDs abajo). Cuenta de servicio propia de esta copia.
# Qué hace, en orden: restic y rclone en versión fija (apt); /etc/z4-backup-cerebro/ (root 700) con la llave de la
# cuenta, rclone.conf y una contraseña nueva para restic; comprueba que ve la carpeta; crea el repo; instala el script
# en /usr/local/sbin y, lo último, el cron (cada día a las 03:41). No lanza la primera copia: eso va aparte.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): nunca desde ~agent, que puede cambiar Claude.
#   1) Copia a una ruta de root de los dos scripts:
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/z4-instala-backup-cerebro.sh \
#             ~agent/claude-config/agent-hz498/scripts/z4-backup-cerebro.sh /usr/local/sbin/z4/
#   2) Revisar esas copias; para cotejar con Claude: sha256sum /usr/local/sbin/z4/z4*backup-cerebro*
#   3) Ejecutar la copia, con la llave JSON de la cuenta de servicio que se ha subido desde el Mac:
#        sudo bash /usr/local/sbin/z4/z4-instala-backup-cerebro.sh ~/llave-cuenta.json
#      La llave se mueve a /etc/z4-backup-cerebro/drive.json y el original se borra con shred. Si ya está ahí
#      (segunda vuelta, tras un fallo), se lanza sin argumento.
# Deshacer: sudo rm /etc/cron.d/z4-backup-cerebro /usr/local/sbin/z4-backup-cerebro; sudo rm -r /etc/z4-backup-cerebro
#   (borra la llave y la contraseña: sin la contraseña, las copias de Drive no se pueden leer); apt remove restic rclone.
set -euo pipefail

# Unidad compartida «backups admin»: 0AAu0_781KJsAUk9PVA (solo de referencia: no va en rclone.conf).
CARPETA=19cQfDQeEukXMC9Od0IcbPMwa0PdJGg4y   # carpeta de la copia (Carlos, 20-dic-2026)
VERSIONES=(restic=0.18.1-3ubuntu1 rclone=1.60.1+dfsg-4ubuntu3.2)
DIR=/etc/z4-backup-cerebro
AQUI="$(cd "$(dirname "$0")" && pwd)"

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
LLAVE=${1:-}
if [ -z "$LLAVE" ]; then
  [ -s "$DIR/drive.json" ] || { echo "Falta la ruta de la llave JSON de la cuenta de servicio." >&2; exit 1; }
fi
[ -f "$AQUI/z4-backup-cerebro.sh" ] || { echo "Falta $AQUI/z4-backup-cerebro.sh (copia los dos scripts)." >&2; exit 1; }
[ -e /etc/cron.d/z4-backup-cerebro ] && { echo "Ya está instalado (/etc/cron.d/z4-backup-cerebro): no se pisa." >&2; exit 1; }
/usr/bin/python3 -I -c 'import json, sys; d = json.load(open(sys.argv[1])); assert d["type"] == "service_account"; print("Cuenta de servicio:", d["client_email"])' "${LLAVE:-$DIR/drive.json}"

echo "== 1. restic y rclone (${VERSIONES[*]})"
DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends "${VERSIONES[@]}"

echo "== 2. Configuración en $DIR"
install -d -m 700 -o root -g root "$DIR"
if [ -n "$LLAVE" ]; then install -m 600 -o root -g root "$LLAVE" "$DIR/drive.json"; shred -u "$LLAVE"; fi
umask 077
cat > "$DIR/rclone.conf" <<EOF
[z4cerebro]
type = drive
scope = drive
service_account_file = $DIR/drive.json
root_folder_id = $CARPETA
EOF
# Sin team_drive: la cuenta solo es Gestor de contenido de la carpeta, no miembro de la unidad, y con team_drive
# rclone pide los datos de la unidad y Drive responde 404 (primera instalación, 20-dic-2026, 17:12).
nueva=0
if [ ! -s "$DIR/restic.pass" ]; then
  openssl rand -base64 33 | tr -d '\n' > "$DIR/restic.pass"
fi
chmod 600 "$DIR/rclone.conf" "$DIR/restic.pass"

echo "== 3. ¿Ve la carpeta de Drive?"
RCLONE_CONFIG=$DIR/rclone.conf rclone lsf z4cerebro: --max-depth 1 >/dev/null
echo "   sí"

echo "== 4. Script y repo de restic"
install -m 755 -o root -g root "$AQUI/z4-backup-cerebro.sh" /usr/local/sbin/z4-backup-cerebro
if ! RCLONE_CONFIG=$DIR/rclone.conf restic --password-file "$DIR/restic.pass" -r rclone:z4cerebro:restic cat config >/dev/null 2>&1; then
  /usr/local/sbin/z4-backup-cerebro --init; nueva=1
fi

echo "== 5. Cron (03:41 cada día)"
cat > /etc/cron.d/z4-backup-cerebro <<'EOF'
# Copia diaria de agent-hz498 a Drive con restic (z4-instala-backup-cerebro.sh, 20-dic-2026)
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
41 3 * * * root /usr/local/sbin/z4-backup-cerebro
EOF
chmod 644 /etc/cron.d/z4-backup-cerebro

ls -l "$DIR" /usr/local/sbin/z4-backup-cerebro /etc/cron.d/z4-backup-cerebro
echo "Instalado. Puedes pegarle a Claude todo lo de ARRIBA de esta línea."
if [ "$nueva" = 1 ]; then
  # La contraseña sale aparte y se borra de la pantalla y del historial de la terminal al terminar, para que no
  # acabe pegada en el chat con el resto de la salida (20-dic-2026: pasó en la primera instalación).
  echo
  echo "Falta guardar la contraseña de restic en tu gestor de contraseñas («restic agent-hz498»): sin ella no se"
  echo "puede restaurar ninguna copia. Al pulsar Enter se enseña; al volver a pulsarlo, se borra la pantalla."
  read -r -p "Enter para verla… " _ </dev/tty
  echo; echo "   $(cat "$DIR/restic.pass")"; echo
  read -r -p "¿Guardada? Enter para borrar la pantalla… " _ </dev/tty
  printf '\033[3J\033[H\033[2J'
  echo "Contraseña borrada de la pantalla. Dile a Claude que siga con la primera copia y las pruebas."
fi
