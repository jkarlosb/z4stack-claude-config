#!/bin/bash
# z4-vigila-vps-ovh.sh: envía un correo a tech@ cuando OVH tenga VPS-1 o VPS-2
# (gama 2027) con Linux en algún centro de datos de Europa que no esté en Reino Unido ni Irlanda.
# Se ejecuta como root desde cron.
#
# Uso: z4-vigila-vps-ovh.sh [--prueba]   (--prueba solo imprime, no envía)
# Consulta la API pública de OVH (sin autenticar). Credenciales SMTP en
# /etc/z4/alertas-smtp.conf (root, 600), las mismas que z4-alerta-disco.sh.
# Avisa una vez por cada cambio en la lista de sitios libres; el estado está en /var/lib/z4-vigila-vps-ovh.

DESTINO=tech@z4studios.com
SMTP_URL=smtp://ssl0.ovh.net:587
CONF=/etc/z4/alertas-smtp.conf
ESTADO=/var/lib/z4-vigila-vps-ovh
API=https://eu.api.ovh.com/v1/vps/order/rule/datacenter
PLANES="vps-2027-model1 vps-2027-model2 vps-2027-model1.LZ vps-2027-model2.LZ"
# Centros de datos que no interesan (Carlos, 8-dic-2026): Erith, Londres (eu-west-eri),
# y Dublín, Irlanda (eu-west-lz-dln). Separados por espacios.
EXCLUIDOS="eu-west-eri eu-west-lz-dln"

libres=""
for plan in $PLANES; do
  if ! json=$(curl -sS --fail --max-time 30 "$API?ovhSubsidiary=ES&planCode=$plan"); then
    echo "$(date '+%F %T') ERROR: la API de OVH no responde ($plan)" >&2
    exit 1
  fi
  libres+=$(jq -r --arg p "$plan" --arg x "$EXCLUIDOS" '.datacenters[]
    | select((.code | startswith("eu-")) and .linuxStatus == "available")
    | select(.code as $c | ($x | split(" ") | index($c)) == null)
    | "\($p) \(.code)"' <<<"$json")$'\n' || exit 1
done
libres=$(sort <<<"$libres" | sed '/^$/d')

if [[ ${1:-} == --prueba ]]; then
  echo "Libres con Linux en Europa (sin UK ni Irlanda: $EXCLUIDOS): ${libres:-ninguno}"
  exit 0
fi

if [[ -z $libres ]]; then
  rm -f "$ESTADO"
  exit 0
fi

if [[ -f $ESTADO && $(cat "$ESTADO") == "$libres" ]]; then
  exit 0
fi

if [[ ! -r $CONF ]]; then
  echo "$(date '+%F %T') ERROR: no se puede leer $CONF" >&2
  exit 1
fi
# shellcheck source=/dev/null
source "$CONF"

asunto="OVH: hay VPS 2027 libres con Linux en Europa (sin UK ni Irlanda)"
cuerpo=$(
  echo "Plan y centro de datos con Linux disponible (API de OVH, $(date '+%F %H:%M %Z')):"
  echo
  echo "$libres"
  echo
  echo "model1 = VPS-1, model2 = VPS-2; .LZ = Local Zone. Sin Reino Unido ni Irlanda ($EXCLUIDOS)."
  echo "Pedido: https://www.ovhcloud.com/es-es/vps/"
  echo
  echo "Se comprueba cada hora, a las :17. Si se agotan y vuelven, avisa otra vez."
  echo
  echo "Verlo tú por CLI (solo lectura, no envía nada), en staging-hz499 ($(hostname)):"
  echo "  /usr/local/sbin/z4-vigila-vps-ovh.sh --prueba"
  echo "Detalle por centro de datos, desde cualquier equipo con curl y jq:"
  cat <<'CLI'
  for p in vps-2027-model1 vps-2027-model2 vps-2027-model1.LZ vps-2027-model2.LZ; do curl -s "https://eu.api.ovh.com/v1/vps/order/rule/datacenter?ovhSubsidiary=ES&planCode=$p" | jq -r --arg p "$p" '.datacenters[] | select(.code|startswith("eu-")) | "\($p) \(.code) linux=\(.linuxStatus)"'; done
CLI
  echo
  echo "Para dejar de vigilar: borrar /etc/cron.d/z4-vigila-vps-ovh en staging-hz499 ($(hostname))."
)

if {
  printf 'From: Servidor <%s>\n' "$SMTP_USER"
  printf 'To: <%s>\n' "$DESTINO"
  printf 'Subject: =?UTF-8?B?%s?=\n' "$(printf '%s' "$asunto" | base64 -w0)"
  printf 'Date: %s\n' "$(date -R)"
  printf 'Content-Type: text/plain; charset=UTF-8\n'
  printf '\n%s\n' "$cuerpo"
} | curl -sS --ssl-reqd --crlf --max-time 60 --url "$SMTP_URL" \
      --mail-from "$SMTP_USER" --mail-rcpt "$DESTINO" \
      -K <(printf 'user = "%s:%s"\n' "$SMTP_USER" "$SMTP_PASS") -T -; then
  printf '%s\n' "$libres" > "$ESTADO"
  echo "$(date '+%F %T') Aviso enviado: $(tr '\n' ' ' <<<"$libres")"
else
  echo "$(date '+%F %T') ERROR: no se ha podido enviar el aviso" >&2
  exit 1
fi
