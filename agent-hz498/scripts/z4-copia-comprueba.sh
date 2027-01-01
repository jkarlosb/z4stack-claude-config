#!/bin/bash
# z4-copia-comprueba.sh — comprobar que una copia de Drive de una web con z4stack está entera, sin llenar el disco.
# (OK de Carlos, 31-dic-2026, lista [16]: al comprobar una a mano llené el disco de pr-elcorreodelorinoco-hz442.)
#
# Uso, desde agent-hz498, con un certificado de root vigente para ese servidor:
#   z4-copia-comprueba.sh <servidor>-root <carpeta en Drive>/<fichero>
#   z4-copia-comprueba.sh pr-elcorreodelorinoco-hz442-root elcorreodelorinoco.com/db.dump-20261231-012610.tgz
# Vale para db.dump-*, httpdocs-*, z4stack-web-* y data-* de do-backup.sh. No escribe la copia en ningún disco: la lee de
# Drive en el servidor, la descifra dentro del contenedor `backups` (la clave no sale de él) y solo cuenta lo que trae.
#
# Frenos: Docker no guarda la salida (--log-driver none); no empieza con menos de MIN_GB libres; mira el disco cada 3 s
# y corta si bajan más de BAJA_MB o si quedan menos de MIN_GB/2; prioridad baja y una sola CPU.
# Sale con 0 solo si acaba en «ENTERA». 3 = cortada por el disco. Otro = no se ha podido comprobar.
# No prueba que se pueda restaurar: solo que se descifra, se descomprime hasta el final y lo que trae dentro.
# Deshacer: nada, no cambia nada en el servidor. Si se corta la conexión: docker rm -f z4-copia-comprueba
set -uo pipefail

MIN_GB=${MIN_GB:-3}; BAJA_MB=${BAJA_MB:-500}

remoto() {
  # Corre en el servidor, como root. $1 = carpeta/fichero, $2 = MIN_GB, $3 = BAJA_MB
  set -uo pipefail
  local ruta=$1 min=$(( $2 * 1024 )) baja=$3 n=z4-copia-comprueba conf=/z4/web/config/backups-gdrive/rclone img clave iter modo
  local ini vigia corte res rc
  libres() { df -Pm /var/lib/docker | awk 'NR==2{print $4}'; }
  case "${ruta##*/}" in
    db.dump-*.sql.gz.enc) clave=Z4_BCK_ENCRYPT_CLIENT_PASSWORD iter=10000 modo=bd_directo ;;  # desde ene-2027, sin tar
    db.dump-*)     clave=Z4_BCK_ENCRYPT_CLIENT_PASSWORD iter=10000 modo=bd ;;
    httpdocs-*)    clave=Z4_BCK_ENCRYPT_CLIENT_PASSWORD iter=10000 modo=lista ;;
    z4stack-web-*|data-*|z4stack-db-*) clave=Z4_BCK_ENCRYPT_Z4_PASSWORD iter=20000 modo=lista ;;
    *) echo "No conozco este tipo de copia: ${ruta##*/}"; return 2 ;;
  esac
  [ "$(docker inspect -f '{{.State.Running}}' backups 2>/dev/null)" = true ] || { echo "El contenedor backups no está en marcha."; return 2; }
  img=$(docker images --format '{{.Repository}}:{{.Tag}}' rclone/rclone | grep -v '<none>' | head -1)
  [ -n "$img" ] || { echo "No hay imagen de rclone en el servidor."; return 2; }
  ini=$(libres)
  [ "$ini" -ge "$min" ] || { echo "Solo quedan ${ini} MB libres (mínimo ${min}): no empiezo."; return 3; }
  echo "Libres antes: ${ini} MB"
  corte=$(mktemp)
  (
    while sleep "${CADA:-3}"; do
      l=$(libres)
      if [ $(( ini - l )) -gt "$baja" ] || [ "$l" -lt $(( min / 2 )) ]; then
        echo "CORTADA: el disco ha pasado de ${ini} a ${l} MB libres." > "$corte"
        docker rm -f "$n" >/dev/null 2>&1
        exit
      fi
    done
  ) &
  vigia=$!
  res=$(
    docker run --rm --pull=never --name "$n" --log-driver none --cpus 1 -v "$conf:/config/rclone:ro" "$img" \
        cat "z4remote:$ruta" </dev/null 2>/dev/null \
      | docker exec -i -e "ITER=$iter" backups bash -c 'set -o pipefail
          export K="${'"$clave"':-}"; [ -n "$K" ] || { cat >/dev/null; exit 9; }
          nice -n19 openssl enc -d -aes-256-cbc -md sha512 -pbkdf2 -iter "$ITER" -pass env:K 2>/dev/null' \
      | if [ "$modo" != lista ]; then
          if [ "$modo" = bd ]; then nice -n19 tar xzO 2>/dev/null; else cat; fi | nice -n19 gzip -dc 2>/dev/null \
            | awk '/^CREATE TABLE/{t++} /^-- Dump completed/{f=1} END{print "tablas: " t+0 "; final del volcado: " (f ? "sí" : "NO"); exit !(f && t)}'
        else
          nice -n19 tar tzf - 2>/dev/null \
            | awk '{n++} $0=="httpdocs/wp-config.php"{c=1} END{print "entradas: " n+0 "; wp-config.php: " (c ? "sí" : "no"); exit !n}'
        fi
    echo "rc=${PIPESTATUS[*]}"
  )
  kill "$vigia" 2>/dev/null; wait "$vigia" 2>/dev/null
  rc=$(sed -n 's/^rc=//p' <<<"$res"); sed '/^rc=/d' <<<"$res"
  echo "Libres después: $(libres) MB"
  if [ -s "$corte" ]; then cat "$corte"; rm -f "$corte"; return 3; fi
  rm -f "$corte"
  if [ "$rc" = "0 0 0" ]; then echo "ENTERA: ${ruta}"; return 0; fi
  echo "NO COMPROBADA: algo ha fallado (Drive, descifrar, contar: $rc)."; return 1
}

principal() {
  [ $# -eq 2 ] || { echo "Uso: $0 <servidor>-root <carpeta>/<fichero>" >&2; return 2; }
  [[ $1 =~ ^[a-z0-9-]+-root$ ]] || { echo "El primer dato es el alias de root del servidor." >&2; return 2; }
  [[ $2 =~ ^[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)+$ && $2 != *..* ]] || { echo "Ruta de Drive no válida: $2" >&2; return 2; }
  { declare -f remoto; printf 'remoto %q %q %q\n' "$2" "$MIN_GB" "$BAJA_MB"; } \
    | ssh -o BatchMode=yes -o LogLevel=ERROR -o ServerAliveInterval=15 "$1" 'sudo -n bash -s'
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
