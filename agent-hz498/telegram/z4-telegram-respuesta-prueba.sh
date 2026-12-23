#!/bin/bash
# Prueba de z4-telegram-respuesta y del seguro de z4-telegram-enviar, sin Telegram: rutas temporales y curl, id, sudo y
# logger falsos. Uso: z4-telegram-respuesta-prueba.sh [z4-telegram-enviar a probar; por defecto, el de esta carpeta]
set -uo pipefail
AQUI=$(cd "$(dirname "$0")" && pwd); ENV_ORIG=${1:-$AQUI/z4-telegram-enviar}
S=$(mktemp -d); trap 'rm -rf "$S"' EXIT
mkdir "$S"/{bin,bandeja,estado}; B=$S/bandeja; E=$S/estado; FALLOS=0
export S
sed "s#^ESTADO=.*#ESTADO=$E; BANDEJA=$B#" "$ENV_ORIG" > "$S/enviar"
sed "s#^BANDEJA=.*#BANDEJA=$B#; s#^ENVIAR=.*#ENVIAR=(sudo -n -u tg_puerta $S/enviar)#" "$AQUI/z4-telegram-respuesta" > "$S/respuesta"
grep -q "ESTADO=$E" "$S/enviar" && grep -q "ENVIAR=(sudo -n -u tg_puerta $S/enviar)" "$S/respuesta" || { echo "no he podido preparar las copias"; exit 1; }
echo '{"groups":{"-100":{},"-200":{}}}' > "$E/access.json"; echo TELEGRAM_BOT_TOKEN=falso > "$E/.env"
echo 'echo tg_puerta' > "$S/bin/id"; echo 'cat >/dev/null' > "$S/bin/logger"
echo 'shift 3; exec bash "$@"' > "$S/bin/sudo"
# curl falso: apunta el destino y el texto; $S/modo decide qué contesta.
cat > "$S/bin/curl" <<'C'
cat >/dev/null; chat=''; texto=''
for a in "$@"; do case $a in chat_id=*) chat=${a#*=};; text=*) texto=${a#*=};; esac; done
modo=$(cat "$S/modo" 2>/dev/null)
case $modo in
  corte) exit 28;; html) echo '<html>502</html>'; exit 0;;
  no) echo '{"ok":false,"description":"Bad Request"}'; exit 0;;
esac
[ "$modo" = lento ] && sleep 0.5
printf '%s|%s\n' "$chat" "$(printf '%s' "$texto" | tail -n +3 | tr '\n' ' ')" >> "$S/enviados"
echo '{"ok":true,"result":{"message_id":1}}'
C
sed -i '1i #!/bin/bash' "$S"/bin/*; chmod +x "$S"/bin/*; export PATH="$S/bin:$PATH"

T=20261222-2101-prueba
nueva() { rm -rf "${B:?}"/* "$B"/.2* "$E/ficheros-enviados.tsv" "$S/enviados" "$S/modo"; touch "$S/enviados"
  printf -- '---\nchat_id: -100\naviso_chat_id: -200\n---\n' > "$B/$T.md"; }
ok() { if [ "$2" = "$3" ]; then echo "  bien: $1"; else echo "  FALLA: $1 (esperado «$3», sale «$2»)"; FALLOS=$((FALLOS+1)); fi; }
R() { bash "$S/respuesta" "$T" > "$S/sal" 2>&1; }
V() { bash "$S/enviar" "$@" > "$S/sal" 2>&1; }
enviados() { wc -l < "$S/enviados"; }
restos() { find "$B" -name '.*' -type f | wc -l; }

echo "1. Los casos del 18 y 22-dic: el vigía avisa y la tarea repite la orden que falló"
nueva; echo "ALARMA" > "$B/$T-respuesta-1.md"; V --aviso "$T" "$B/$T-respuesta-1.md"; ok "sale la alarma del vigía" "$(cat "$S/enviados")" "-200|ALARMA"
( set -o noclobber; echo "tranquilos" > "$B/$T-respuesta-1.md" ) 2>/dev/null
V "$T" "$B/$T-respuesta-1.md"; rc=$?
ok "el envío repetido se rechaza" "$rc" 6; ok "la alarma ha salido una sola vez" "$(enviados)" 1
echo "2. Lo mismo con el script nuevo"
echo "tranquilos" | R; ok "sale bien" $? 0
ok "envía su texto y al grupo del equipo" "$(tail -1 "$S/enviados")" "-100|tranquilos"
ok "la alarma sigue intacta" "$(cat "$B/$T-respuesta-1.md")" ALARMA; ok "crea respuesta-2" "$(cat "$B/$T-respuesta-2.md")" tranquilos
echo "3. Tres seguidos, con huecos y del 9 al 10"
nueva; echo x > "$B/$T-respuesta-3.md"; echo x > "$B/$T-respuesta-08.md"
for i in a b c; do echo "$i" | R; done
ok "9, 10 y 11, cada uno con lo suyo" "$(cat "$B/$T"-respuesta-{9,10,11}.md | tr -d '\n')" abc
ok "enviados en orden" "$(cut -d'|' -f2 "$S/enviados" | tr -d '\n')" abc
echo "4. Ocho a la vez, tres rondas"
nueva
for r in 1 2 3; do for i in 1 2 3 4 5 6 7 8; do echo "r$r-$i" | bash "$S/respuesta" "$T" >/dev/null 2>&1 & done; wait; done
ok "24 ficheros" "$(find "$B" -name '*-respuesta-*' | wc -l)" 24; ok "24 textos distintos enviados" "$(sort -u "$S/enviados" | wc -l)" 24
echo "5. Textos no válidos: no crea ni envía nada"
nueva; : | R; ok "vacío" $? 2; printf ' \n\n' | R; ok "solo espacios" $? 2
printf 'ñ%.0s' $(seq 4001) | R; ok "4001 caracteres" $? 2
T2=$T; T=20261222-2101-no-existe; echo hola | R; ok "tarea sin ficha" $? 2; T='../x'; echo hola | R; ok "tarea no válida" $? 2; T=$T2
ok "sin ficheros" "$(find "$B" -type f | wc -l)" 1; ok "sin envíos" "$(enviados)" 0
printf 'ñ%.0s' $(seq 4000) | R; ok "4000 justos sí" $? 0
echo "6. Telegram dice que no: se aparta el fichero y el reintento sale"
nueva; echo no > "$S/modo"; echo hola | R; ok "código" $? 4
ok "no queda respuesta-1" "$(find "$B" -name '*-respuesta-*' | wc -l)" 0; ok "queda apartado" "$(cat "$B/$T"-no-enviada-1-*.md)" hola
rm "$S/modo"; echo hola | R; ok "reintento" $? 0; ok "un envío" "$(enviados)" 1
echo "7. Telegram no contesta o contesta algo raro: «no sé si ha llegado» y el fichero se queda"
for m in corte html; do nueva; echo $m > "$S/modo"; echo hola | R; ok "$m" $? 5; ok "$m, fichero" "$(cat "$B/$T-respuesta-1.md")" hola; done
echo "8. Vigías: si falla el primer grupo, el mismo fichero sale por el otro, y un reintento tras un fallo también"
nueva; echo AL > "$B/$T-respuesta-1.md"; echo no > "$S/modo"; V --aviso "$T" "$B/$T-respuesta-1.md"; ok "falla URGENCIAS" $? 4
rm "$S/modo"; V "$T" "$B/$T-respuesta-1.md"; ok "sale por el del equipo" $? 0
echo "AL2" > "$B/$T-respuesta-1.md"; V "$T" "$B/$T-respuesta-1.md"; ok "mismo fichero con texto nuevo, sale" $? 0
echo "9. Dos envíos a la vez del mismo fichero: sale uno"
nueva; echo lento > "$S/modo"; echo uno > "$B/$T-x.md"; bash "$S/enviar" "$T" "$B/$T-x.md" >/dev/null 2>&1 & bash "$S/enviar" "$T" "$B/$T-x.md" >/dev/null 2>&1; wait
ok "un envío" "$(enviados)" 1
echo "10. Si la lista no se puede leer ni escribir, la alarma sale igual"
nueva; mkdir "$E/ficheros-enviados.tsv"; echo uno > "$B/$T-x.md"; V "$T" "$B/$T-x.md"; ok "sale" $? 0; ok "y avisa" "$(grep -c 'no he podido apuntarlo' "$S/sal")" 1; rmdir "$E/ficheros-enviados.tsv"
ok "sin temporales en la bandeja" "$(restos)" 0
echo; if [ "$FALLOS" = 0 ]; then echo "TODO BIEN"; else echo "$FALLOS FALLOS"; exit 1; fi
