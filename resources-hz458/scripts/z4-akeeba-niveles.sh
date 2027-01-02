#!/usr/bin/env bash
# z4-akeeba-niveles.sh — cambia el lanzador de copias de Akeeba (resources-hz458) a los niveles
# aprobados por Carlos el 31-dic-2026 y quita las webs que ya no son de Z4.
# Corre EN resources-hz458. El fichero lleva claves: nunca se enseña una línea entera.
#
#   bash -s -- simula              solo lectura (vale con agent): qué quedaría, sin claves
#   sudo bash -s -- aplica         copia, cambia el fichero, reconstruye la imagen y recrea el contenedor
#   … simula|aplica solo-quita     solo quita las webs que no son de Z4 (84 -> 51) y deja las demás a diario.
#      Es lo que está puesto desde el 1-ene-2027: el mantenimiento se vende con «copias diarias en la nube»
#      (Servicios paquetizados). No aplicar los niveles sin que Carlos decida sobre eso.
#   … simula|aplica solo-fallan    quita solo las 5 webs cuya copia falla siempre (51 -> 36; Carlos, 2-ene-2027).
#      Beagle y Calcao, a la espera de Nuria: si tienen la copia contratada, se arregla y se vuelven a poner.
#   sudo bash -s -- deshacer       vuelve a la última copia hecha por este script y a su imagen
#
# Perfiles de Akeeba (comprobado en 8 webs el 31-dic-2026): 1 completa, 2 cambios, 3 base de datos.
set -euo pipefail
TMPZ4=""
DIR=${DIR:-/z4/akeeba-cron-2}
F=$DIR/cron/cron.config
CONT=cron-akeeba_2
ESPERA_ANTES=${ESPERA_ANTES:-84}
ESPERA_DESPUES=${ESPERA_DESPUES:-45}
SOLO=0

# Transforma stdin -> stdout. Una línea activa: 5 campos de hora, root, bash, …, URL, perfil, clave, >> log
transforma() {
  awk -v solo="$SOLO" '
    BEGIN {
      split("next.z4studios.com latamadrid.com tuviajeacostarica.com elpatiodemarisol.com casaherrera.es lslolos.com noblesyasociados.es simocaravaning.es mariamorenozapatos.es desguacescaceres.eu enlloyaviation.com", q, " ")
      if (solo==2) split("artesaniaarabar.es xpramerican.com equipate77.com beaglepharma.com calcaolowcost.es", q, " ")
      for (i in q) quita[q[i]] = 1
      # nivel dos: día de la semana de los cambios de ficheros
      dos["doncopion.es"]=1; dos["reformadohogar.com"]=2; dos["holaducha.es"]=3; dos["decoflormadrid.es"]=4; dos["somoslievre.com"]=5
      # nivel tres: día de la semana de la base de datos
      tres["viraliza369.com"]=1; tres["afnaturdevise.com"]=2; tres["elcerebrodeaparicio.com"]=3
      # nivel cuatro: día del mes de la base de datos
      cuatro["noroestesalud.com"]=28; cuatro["swaspain.com"]=25; cuatro["profesionalesfarmaceuticos.com"]=27
    }
    /^[ \t]*(#|$)/ { print; next }
    {
      web=""; perfil=""
      for (i=7; i<=NF; i++) {
        if (web=="" && match($i, /[a-z0-9-]+(\.[a-z0-9-]+)*\.(com|es|eu)/)) { web=substr($i, RSTART, RLENGTH); sub(/^www\./, "", web) }
        else if (web!="" && perfil=="" && $i ~ /^[1-9]$/) perfil=$i
      }
      if (web=="" || perfil=="") { print "ERROR: línea " NR " sin web o sin perfil" > "/dev/stderr"; mal=1; exit }
      if (web in quita) next
      if (solo>=1) { print; next }
      m=$1; h=$2; d=$3; mes=$4; s=$5
      if (web in dos && perfil=="2") s=dos[web]
      if (web in tres) { if (perfil=="2") next; if (perfil=="3") s=tres[web] }
      if (web in cuatro) { if (perfil=="2") next; if (perfil=="3") d=cuatro[web]; if (perfil=="1") mes="1,7" }
      if (m" "h" "d" "mes" "s == $1" "$2" "$3" "$4" "$5) { print; next }
      resto=$0
      for (i=1; i<=5; i++) sub(/^[ \t]*[^ \t]+/, "", resto)
      print m, h, d, mes, s resto
    }
    END { if (mal) exit 1 }
  '
}

# Tabla sin claves: horario, web y perfil
tabla() {
  awk '!/^[ \t]*(#|$)/ {
    web="?"; p="?"
    for (i=7; i<=NF; i++) { if (web=="?" && match($i, /[a-z0-9-]+(\.[a-z0-9-]+)*\.(com|es|eu)/)) web=substr($i, RSTART, RLENGTH); else if (web!="?" && p=="?" && $i ~ /^[1-9]$/) p=$i }
    printf "%s\tperfil %s\t%s %s %s %s %s\n", web, p, $1, $2, $3, $4, $5 }' | sort
}
activas() { grep -cvE '^[[:space:]]*(#|$)' || true; }
# Huella de lo que no es horario (web, perfil, clave…): lo que queda tiene que estar igual que antes
resto() { grep -vE '^[[:space:]]*(#|$)' | awk '{ for (i=1;i<=5;i++) $i=""; print }' | sed -E 's/^ +//' | sort; }

comprueba() { # $1 antes, $2 después
  local a b sobra
  a=$(activas < "$1"); b=$(activas < "$2")
  [ "$a" = "$ESPERA_ANTES" ] || { echo "ERROR: el fichero tiene $a líneas activas y esperaba $ESPERA_ANTES: ha cambiado, no sigo" >&2; return 1; }
  [ "$b" = "$ESPERA_DESPUES" ] || { echo "ERROR: quedarían $b líneas y esperaba $ESPERA_DESPUES" >&2; return 1; }
  sobra=$(comm -13 <(resto < "$1") <(resto < "$2") | wc -l)
  [ "$sobra" = 0 ] || { echo "ERROR: $sobra líneas han cambiado en algo más que el horario" >&2; return 1; }
  cmp -s <(grep -E '^[[:space:]]*(#|$)' "$1") <(grep -E '^[[:space:]]*(#|$)' "$2") || { echo "ERROR: han cambiado los comentarios" >&2; return 1; }
  echo "Líneas activas: $a -> $b; claves y webs que quedan, sin cambios"
}

compose() { if docker compose version >/dev/null 2>&1; then docker compose "$@"; else docker-compose "$@"; fi; }

principal() {
  local orden=${1:-} T marca img
  case "${2:-}" in "") ;; solo-quita) SOLO=1; ESPERA_DESPUES=51 ;; solo-fallan) SOLO=2; ESPERA_ANTES=51; ESPERA_DESPUES=36 ;; *) echo "ERROR: opción no válida: $2" >&2; return 2 ;; esac
  umask 077
  T=$(mktemp -d); TMPZ4=$T; trap 'rm -rf "${TMPZ4:-}"' EXIT
  case "$orden" in
    simula)
      transforma < "$F" > "$T/nuevo"
      comprueba "$F" "$T/nuevo"
      echo "--- se quita (-) y queda (+)"
      diff <(tabla < "$F") <(tabla < "$T/nuevo") | grep '^[<>]' | sed 's/^</-/; s/^>/+/' || true ;;
    aplica)
      [ "$(id -u)" = 0 ] || { echo "ERROR: hace falta root" >&2; return 2; }
      if docker ps --format '{{.Image}}' | grep -q remotecli; then echo "ERROR: hay una copia en marcha; repetir al acabar" >&2; return 1; fi
      transforma < "$F" > "$T/nuevo"
      comprueba "$F" "$T/nuevo"
      marca=$(date +%Y%m%d-%H%M%S)
      cp -p --no-clobber "$F" "$F.z4-$marca"; cmp "$F" "$F.z4-$marca"
      # Lo que corre no es la imagen: el 1-dic-2026 se cambiaron ficheros dentro del contenedor. Se guarda el contenedor.
      cmp <(docker exec "$CONT" cat /etc/cron.d/docker | grep -vE '^[[:space:]]*(#|$)') <(grep -vE '^[[:space:]]*(#|$)' "$F") || { echo "ERROR: el contenedor no corre el mismo horario que el fichero: mirar antes de seguir" >&2; return 1; }
      cmp <(docker exec "$CONT" cat /backup.sh) "$DIR/cron/backup.sh" || { echo "ERROR: backup.sh distinto en el contenedor" >&2; return 1; }
      docker commit "$CONT" "z4-akeeba-cron-antes:$marca" >/dev/null
      cat "$T/nuevo" > "$F"            # conserva dueño y permisos
      cd "$DIR"
      if ! compose build cron-akeeba > "$T/build.log" 2>&1; then
        cat "$F.z4-$marca" > "$F"; echo "ERROR: la imagen no se construye; fichero devuelto y contenedor sin tocar" >&2; tail -5 "$T/build.log" >&2; return 1
      fi
      compose up -d cron-akeeba
      sleep 3
      [ "$(docker inspect -f '{{.State.Running}}' "$CONT")" = true ] || { echo "ERROR: el contenedor no arranca: ejecutar deshacer" >&2; return 1; }
      docker exec "$CONT" cat /etc/cron.d/docker | cmp - "$F" || { echo "ERROR: el contenedor no lleva el fichero nuevo" >&2; return 1; }
      echo "HECHO: $marca. Copia: $F.z4-$marca; imagen anterior: z4-akeeba-cron-antes:$marca" ;;
    deshacer)
      [ "$(id -u)" = 0 ] || { echo "ERROR: hace falta root" >&2; return 2; }
      marca=$(find "$DIR/cron" -maxdepth 1 -name 'cron.config.z4-*' | sort | tail -1); marca=${marca##*.z4-}
      [ -n "$marca" ] || { echo "ERROR: no hay copia de este script" >&2; return 1; }
      cat "$F.z4-$marca" > "$F"
      cd "$DIR"; img=$(docker inspect -f '{{.Config.Image}}' "$CONT")
      docker tag "z4-akeeba-cron-antes:$marca" "$img"
      compose up -d --no-build --force-recreate cron-akeeba
      cmp <(docker exec "$CONT" cat /etc/cron.d/docker | grep -vE '^[[:space:]]*(#|$)') <(grep -vE '^[[:space:]]*(#|$)' "$F") && echo "DESHECHO: vuelve a la copia $marca" ;;
    *) echo "uso: simula | aplica | deshacer" >&2; return 2 ;;
  esac
}
# Se lanza por «bash -s» (sin BASH_SOURCE) o directo; con source solo carga las funciones
if [ "${BASH_SOURCE[0]:-$0}" = "$0" ]; then principal "$@"; fi
