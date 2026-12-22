#!/bin/bash
# z4-alerta-web.sh (Z4, 22-dic-2026): avisa por correo a tech@ cuando la web (ficheros + base de datos) se
# acerca a los GB contratados. Solo avisa: nunca limita ni borra nada. Root, una vez al día desde /etc/cron.d.
# Uso: z4-alerta-web.sh [GB del primer aviso] [GB contratados]     (por defecto 40 y 45)
# Avisa al cruzar cada nivel y lo repite cada 7 días mientras siga ahí. Estado: /var/lib/z4-alerta-web
# (0 = por debajo, 1 = pasó del primer aviso, 2 = pasó de lo contratado).
# Credenciales: /etc/z4/alertas-smtp.conf (root, 600), las mismas que z4-alerta-disco.sh.
set -uo pipefail
N1=${1:-40}; N2=${2:-45}
CARPETAS=(/z4/web/httpdocs /z4/web/data)
DESTINO=tech@z4studios.com
SMTP_URL=smtp://ssl0.ovh.net:587
CONF=/etc/z4/alertas-smtp.conf
ESTADO=/var/lib/z4-alerta-web
REPETIR=$((7 * 86400))

mide() { du -sm "${CARPETAS[@]}" 2>/dev/null | awk '{t+=$1} END {print t+0}'; }

envia() {  # asunto, cuerpo
  # shellcheck source=/dev/null
  . "$CONF" || return 1
  { printf 'From: Servidor <%s>\nTo: <%s>\n' "$SMTP_USER" "$DESTINO"
    printf 'Subject: =?UTF-8?B?%s?=\n' "$(printf '%s' "$1" | base64 -w0)"
    printf 'Date: %s\nContent-Type: text/plain; charset=UTF-8\n\n%s\n' "$(date -R)" "$2"
  } | curl -sS --ssl-reqd --crlf --max-time 60 --url "$SMTP_URL" --mail-from "$SMTP_USER" --mail-rcpt "$DESTINO" \
      -K <(printf 'user = "%s:%s"\n' "$SMTP_USER" "$SMTP_PASS") -T -
}

principal() {
  local mb gb nivel=0 antes=0 cuando=0 cuerpo
  mb=$(mide)
  [ "$mb" -gt 0 ] || { echo "$(date '+%F %T') ERROR: no he podido medir la web" >&2; return 1; }
  gb=$(awk -v m="$mb" 'BEGIN{printf "%.1f", m/1024}')
  [ "$mb" -ge $((N1 * 1024)) ] && nivel=1
  [ "$mb" -ge $((N2 * 1024)) ] && nivel=2
  if [ "$nivel" = 0 ]; then echo 0 > "$ESTADO"; return 0; fi
  if [ -s "$ESTADO" ]; then read -r antes < "$ESTADO"; cuando=$(stat -c %Y "$ESTADO"); fi
  if [ "$nivel" -le "$antes" ] && [ $(($(date +%s) - cuando)) -lt "$REPETIR" ]; then return 0; fi
  cuerpo="La web de $(hostname) ocupa $gb GB entre ficheros y base de datos. Contratados: $N2 GB.
Es solo un aviso: la web sigue funcionando y no se ha limitado nada. Se repite cada 7 días mientras siga por encima de $N1 GB.

Lo que más ocupa (MB):
$(du -m --max-depth=3 "${CARPETAS[@]}" 2>/dev/null | sort -rn | head -n 15)"
  if envia "AVISO: la web de $(hostname) ocupa $gb GB (contratados $N2 GB)" "$cuerpo"; then
    echo "$nivel" > "$ESTADO"
    echo "$(date '+%F %T') aviso enviado: $gb GB"
  else
    echo "$(date '+%F %T') ERROR: no se ha podido enviar el aviso ($gb GB)" >&2
    return 1
  fi
}

if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal; fi
