#!/usr/bin/env bash
# Z4 (7-dic-2026): alta y baja de una CA de usuarios SSH en todos los servidores.
# Se ejecuta en agent-hz498. Toca /etc/ssh/z4-ca-usuarios.pub (TrustedUserCAKeys):
# sshd lo lee en cada inicio de sesión, así que no hace falta recargar ssh.
#
#   z4-ca.sh listar                              qué CA acepta cada servidor (solo lectura)
#   z4-ca.sh alta <ca.pub>       [servidor...]   añade la CA (si ya está, no hace nada)
#   z4-ca.sh baja <SHA256:huella> [servidor...]  quita la CA; nunca la última (te quedarías fuera)
#
# Sin servidores, actúa en todos. Prod hz492 no está: no se toca sin Carlos.
# alta y baja necesitan root: staging pide la contraseña de sudo de akuario; el resto
# entra por docker. Hacen falta los certificados admin-* vigentes (ssh-keygen -Lf).
# Cada cambio deja una copia con fecha junto al fichero. Deshacer en un servidor:
#   cp -p /etc/ssh/z4-ca-usuarios.pub.bck-<fecha> /etc/ssh/z4-ca-usuarios.pub
set -euo pipefail

SERVIDORES=(staging-hz499 foros-hz470 resources-hz458 z4studios-com-hz455)
declare -A IMAGEN=(
  [foros-hz470]=androidforos-web:latest
  [resources-hz458]=akeeba-cron-2-cron-akeeba
  [z4studios-com-hz455]=php:8.3-fpm
)

# Lo que se ejecuta como root en cada servidor. $1 = alta|baja, $2 = clave en base64 | huella.
# Z4_CA_FICHERO solo existe para probar el script en local con un fichero de prueba.
REMOTO=$(cat <<'EOF'
set -euo pipefail
F=${Z4_CA_FICHERO:-/etc/ssh/z4-ca-usuarios.pub}
acc=$1; dato=$2
B=$F.bck-$(date +%Y%m%d-%H%M%S)-$$
huellas() { ssh-keygen -lf "$1" | awk '{print $2}'; }
case $acc in
  alta)
    tmp=$(mktemp)
    printf '%s\n' "$dato" | base64 -d > "$tmp"
    if ! h=$(huellas "$tmp") || [ "$(printf '%s\n' "$h" | grep -c .)" != 1 ]; then
      rm -f "$tmp"; echo "ERROR: el .pub no es una sola clave válida"; exit 20
    fi
    if huellas "$F" | grep -qxF "$h"; then rm -f "$tmp"; echo "Ya estaba: $h"; exit 0; fi
    cp -p "$F" "$B"
    cat "$tmp" >> "$F"
    rm -f "$tmp"
    ;;
  baja)
    if ! huellas "$F" | grep -qxF "$dato"; then echo "No estaba: $dato"; exit 0; fi
    if [ "$(huellas "$F" | grep -c .)" -le 1 ]; then
      echo "ERROR: es la única CA del servidor; no se quita (nadie podría entrar con certificado)"; exit 21
    fi
    cp -p "$F" "$B"
    nuevo=$(mktemp)
    while IFS= read -r l || [ -n "$l" ]; do
      case $l in ''|'#'*) printf '%s\n' "$l" >> "$nuevo"; continue ;; esac
      h=$(printf '%s\n' "$l" | ssh-keygen -lf - | awk '{print $2}')
      [ "$h" = "$dato" ] || printf '%s\n' "$l" >> "$nuevo"
    done < "$F"
    cat "$nuevo" > "$F"   # cat y no mv: conserva dueño y permisos
    rm -f "$nuevo"
    ;;
  *) echo "ERROR: acción desconocida: $acc"; exit 2 ;;
esac
if ! ssh-keygen -lf "$F" > /dev/null; then
  cp -p "$B" "$F"; echo "ERROR: el fichero no quedaba válido; restaurada la copia"; exit 22
fi
echo "Copia: $B"
ssh-keygen -lf "$F"
EOF
)

uso() { sed -n '5,7p' "$0" | sed 's/^# *//' >&2; exit 2; }

# Ejecuta REMOTO como root en el servidor $1 con la acción $2 y el dato $3.
# Script y datos van en base64 (o como huella), así que no hay problemas de comillas.
como_root() {
  local s=$1 acc=$2 dato=$3 b64 orden
  b64=$(printf '%s' "$REMOTO" | base64 -w0)
  orden="echo $b64 | base64 -d | bash -s -- $acc $dato"
  if [ "$s" = staging-hz499 ]; then
    ssh -t staging-hz499-admin "sudo bash -c '$orden'"
  else
    # shellcheck disable=SC2029  # la orden se monta aquí a propósito
    ssh "$s-admin" "docker run --rm --pull=never --privileged --pid=host --entrypoint nsenter ${IMAGEN[$s]} -t 1 -m -u -i -n -p -- bash -c '$orden'"
  fi
}

[ $# -ge 1 ] || uso
ACC=$1; shift
case $ACC in
  listar)
    for s in "${SERVIDORES[@]}"; do
      echo "== $s"
      ssh -o BatchMode=yes "$s" 'ssh-keygen -lf /etc/ssh/z4-ca-usuarios.pub' || echo "ERROR: no se pudo leer"
    done
    exit 0
    ;;
  alta)
    [ $# -ge 1 ] || uso
    PUB=$1; shift
    [ "$(ssh-keygen -lf "$PUB" | grep -c .)" = 1 ] || { echo "ERROR: $PUB no es una sola clave pública" >&2; exit 1; }
    case $(head -c 3 "$PUB") in ssh|sk-|ecd) ;; *) echo "ERROR: $PUB no parece una clave pública OpenSSH" >&2; exit 1 ;; esac
    DATO=$(base64 -w0 < "$PUB")
    echo "CA que se añade: $(ssh-keygen -lf "$PUB")"
    ;;
  baja)
    [ $# -ge 1 ] || uso
    DATO=$1; shift
    [[ $DATO =~ ^SHA256:[A-Za-z0-9+/]{43}$ ]] || { echo "ERROR: la huella tiene que ser SHA256:… (43 caracteres)" >&2; exit 1; }
    echo "CA que se quita: $DATO"
    ;;
  *) uso ;;
esac

if [ $# -gt 0 ]; then DESTINOS=("$@"); else DESTINOS=("${SERVIDORES[@]}"); fi
for s in "${DESTINOS[@]}"; do
  [[ -v "IMAGEN[$s]" || $s = staging-hz499 ]] || { echo "ERROR: servidor desconocido: $s" >&2; exit 1; }
done

FALLOS=()
for s in "${DESTINOS[@]}"; do
  echo "== $s"
  como_root "$s" "$ACC" "$DATO" || FALLOS+=("$s")
done
if [ ${#FALLOS[@]} -gt 0 ]; then
  echo "FALLÓ en: ${FALLOS[*]}. Repítelo solo en esos: $0 $ACC <…> ${FALLOS[*]}" >&2
  exit 1
fi
echo "OK en todos: ${DESTINOS[*]}"
