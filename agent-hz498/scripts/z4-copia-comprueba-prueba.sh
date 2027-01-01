#!/bin/bash
# Prueba de z4-copia-comprueba.sh sin entrar en ningún servidor: ssh, sudo, df y docker simulados; openssl, tar y gzip de
# verdad, con copias cifradas como las de do-backup.sh. Uso: z4-copia-comprueba-prueba.sh   (termina en «N bien, 0 mal»)
set -uo pipefail
AQUI=$(cd "$(dirname "$0")" && pwd); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
mkdir -p "$T/bin" "$T/drive/web.com" "$T/httpdocs/wp-content"; export T
export Z4_BCK_ENCRYPT_CLIENT_PASSWORD=cliente Z4_BCK_ENCRYPT_Z4_PASSWORD=z4
cat > "$T/bin/ssh" <<'S'
#!/bin/bash
exec bash -s
S
cat > "$T/bin/df" <<'S'
#!/bin/bash
echo "cabecera"; echo "x x x $(cat "$T/libres") x x"
S
cat > "$T/bin/docker" <<'S'
#!/bin/bash
echo "$*" >> "$T/docker.log"
case $1 in
  inspect) cat "$T/estado" ;;
  images) echo "rclone/rclone:1.58.1" ;;
  run) f=${*: -1}; echo $$ > "$T/pid"; if [ -e "$T/lento" ]; then head -c 2000 "$T/drive/${f#z4remote:}"; exec sleep 30; fi; exec cat "$T/drive/${f#z4remote:}" ;;
  rm) kill "$(cat "$T/pid")" ;;
  exec) shift; while [ "$1" != backups ]; do [ "$1" = -e ] && { export "${2?}"; shift; }; shift; done; shift; exec "$@" ;;
esac
S
chmod +x "$T"/bin/*; export PATH="$T/bin:$PATH" CADA=0.3
cifra() { openssl enc -e -aes-256-cbc -md sha512 -pbkdf2 -iter "$1" -salt -pass "pass:$2"; }
D=$T/drive/web.com
{ echo 'CREATE TABLE `a` (x int);'; echo 'CREATE TABLE `b` (x int);'; seq 1 60000; echo '-- Dump completed on 2026-12-31'; } | gzip > "$T/db.sql.gz"
{ echo 'CREATE TABLE `a` (x int);'; seq 1 60000; } | gzip > "$T/corto.sql.gz"
tar czf - -C "$T" db.sql.gz | cifra 10000 cliente > "$D/db.dump-1.tgz"
tar czf - -C "$T" corto.sql.gz | cifra 10000 cliente > "$D/db.dump-sinfinal.tgz"
cifra 10000 cliente < "$T/db.sql.gz" > "$D/db.dump-2.sql.gz.enc"
cifra 10000 cliente < "$T/corto.sql.gz" > "$D/db.dump-sinfinal.sql.gz.enc"
head -c 60000 "$D/db.dump-2.sql.gz.enc" > "$D/db.dump-cortada.sql.gz.enc"
echo x > "$T/httpdocs/wp-config.php"; head -c 300000 /dev/urandom > "$T/httpdocs/wp-content/foto.jpg"
tar czf - -C "$T" httpdocs | cifra 10000 cliente > "$D/httpdocs-1.gz"
tar czf - -C "$T" httpdocs | cifra 20000 z4 > "$D/z4stack-web-1.tgz"
head -c 150000 "$D/httpdocs-1.gz" > "$D/httpdocs-cortada.gz"
tar czf - -C "$T" httpdocs | cifra 10000 otra > "$D/httpdocs-otraclave.gz"
bien=0; mal=0
caso() { # nombre, código esperado, texto esperado, fichero
  local s rc; s=$("$AQUI/z4-copia-comprueba.sh" servidor-root "web.com/$4" 2>&1); rc=$?
  if [ $rc = "$2" ] && grep -q "$3" <<<"$s"; then bien=$((bien+1)); echo "bien: $1"; else mal=$((mal+1)); echo "MAL: $1 (rc=$rc)"; echo "$s"; fi
}
echo 9000 > "$T/libres"; echo true > "$T/estado"
for i in 1 2 3; do caso "base de datos, vez $i" 0 "tablas: 2; final del volcado: sí" db.dump-1.tgz; done
caso "base de datos, formato nuevo" 0 "tablas: 2; final del volcado: sí" db.dump-2.sql.gz.enc
caso "formato nuevo sin su final" 1 "final del volcado: NO" db.dump-sinfinal.sql.gz.enc
caso "formato nuevo cortado" 1 "NO COMPROBADA" db.dump-cortada.sql.gz.enc
caso "ficheros" 0 "entradas: 4; wp-config.php: sí" httpdocs-1.gz
caso "configuración, con la otra clave" 0 "ENTERA" z4stack-web-1.tgz
caso "volcado sin su final" 1 "final del volcado: NO" db.dump-sinfinal.tgz
caso "fichero cortado" 1 "NO COMPROBADA" httpdocs-cortada.gz
caso "clave equivocada" 1 "NO COMPROBADA" httpdocs-otraclave.gz
caso "fichero que no existe" 1 "NO COMPROBADA" httpdocs-nada.gz
caso "tipo desconocido" 2 "No conozco" otra-cosa.gz
echo 2000 > "$T/libres"; caso "poco disco al empezar" 3 "no empiezo" httpdocs-1.gz
echo 9000 > "$T/libres"; : > "$T/lento"; ( sleep 1; echo 8000 > "$T/libres" ) &
ini=$(date +%s); caso "el disco baja 1 GB a mitad" 3 "CORTADA: el disco ha pasado de 9000 a 8000" httpdocs-1.gz
[ $(( $(date +%s) - ini )) -lt 8 ] && echo "bien: cortada enseguida" || { mal=$((mal+1)); echo "MAL: tardó en cortar"; }
rm "$T/lento"; echo false > "$T/estado"; caso "contenedor parado" 2 "no está en marcha" httpdocs-1.gz
if grep '^run' "$T/docker.log" | grep -qv -- '--log-driver none'; then mal=$((mal+1)); echo "MAL: docker run sin --log-driver none"; else bien=$((bien+1)); echo "bien: siempre --log-driver none"; fi
if "$AQUI/z4-copia-comprueba.sh" servidor 'web.com/x;id' >/dev/null 2>&1; then mal=$((mal+1)); echo "MAL: acepta datos raros"; else bien=$((bien+1)); echo "bien: rechaza datos raros"; fi
echo "$bien bien, $mal mal"; [ $mal = 0 ]
