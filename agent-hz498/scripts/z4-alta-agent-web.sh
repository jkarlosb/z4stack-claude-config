#!/bin/bash
# Z4 (9-dic-2026): alta de agent-web, la «escritura web» de Claude desde agent-hz498: contenido
# de WordPress (páginas, Elementor, ACF, medios) como www-data dentro del contenedor, sin root.
# Solo se entra con un certificado web-<srv> que firma Carlos para cada tarea (z4-firma, +30m…).
# sudo solo para dos órdenes fijas, propiedad de root:
#   z4-wp <args de wp-cli>   = docker exec -i -u www-data <contenedor> wp <args>
#   z4-wp-copia              = copia de la base de datos en /z4/backups/claude-<fecha>/ con hash
# Ojo: wp eval-file ejecuta PHP como www-data; el alcance es «todo ese WordPress», no el servidor.
# Sin corte de systemd (a diferencia de agent-root): z4-web-sesion rechaza órdenes nuevas con el
# certificado caducado y corta las que siguen al caducar (timeout). Lo que se deje a propósito en
# segundo plano (setsid) seguiría pudiendo usar z4-wp (riesgo aceptado por Carlos, 9-dic-2026),
# así que en cada acceso z4-web-sesion busca procesos de agent-web de sesiones ya cerradas y, si
# los hay, no deja pasar la orden y lo apunta en el journal (z4-web, prioridad warning).
# Uso (como root): z4-alta-agent-web.sh <principal> <contenedor>   p. ej. web-z4studios web
# Cortar al momento: rm /etc/ssh/principales/agent-web
# Deshacer entero: cp -p 90-z4-ca.conf.bck-<fecha> 90-z4-ca.conf && systemctl reload ssh;
#   rm /etc/ssh/principales/agent-web /etc/sudoers.d/z4-agent-web /usr/local/sbin/z4-web-sesion \
#      /usr/local/sbin/z4-wp /usr/local/sbin/z4-wp-copia; userdel -r agent-web
set -euo pipefail
P=${1:?falta el principal (web-<srv>)}
C=${2:?falta el contenedor de WordPress (p. ej. web)}
U=agent-web
N=2004
F=/etc/ssh/sshd_config.d/90-z4-ca.conf
B=$F.bck-$(date +%Y%m%d-%H%M%S)
S=/etc/sudoers.d/z4-agent-web
W=/usr/local/sbin/z4-web-sesion
WP=/usr/local/sbin/z4-wp
CP=/usr/local/sbin/z4-wp-copia
PR=/etc/ssh/principales/$U

case $P in web-*) ;; *) echo "principal raro: $P (se espera web-<srv>)"; exit 16 ;; esac
case $C in *[!a-zA-Z0-9_.-]*|'') echo "nombre de contenedor raro: $C"; exit 17 ;; esac
if getent passwd "$U" >/dev/null; then echo "$U ya existe"; exit 10; fi
if getent passwd "$N" >/dev/null || getent group "$N" >/dev/null; then echo "uid o gid $N ocupado"; exit 11; fi
H=$(find / -xdev \( -uid "$N" -o -gid "$N" \) -print -quit 2>/dev/null || true)
if [ -n "$H" ]; then echo "hay ficheros del uid/gid $N: $H"; exit 12; fi
if grep -q "Match User $U" "$F"; then echo "$F ya tiene el bloque de $U"; exit 14; fi
if [ -e "$PR" ] || [ -e "$S" ] || [ -e "$W" ] || [ -e "$WP" ] || [ -e "$CP" ]; then
  echo "ya existe $PR, $S, $W, $WP o $CP"; exit 15
fi

# 0) El contenedor: que exista, que tenga wp y que www-data dentro no llegue al host
docker exec -u www-data "$C" wp --version
# shellcheck disable=SC2016  # plantilla de docker inspect, no de bash
R=$(docker inspect -f '{{.HostConfig.Privileged}} {{.HostConfig.PidMode}} {{.HostConfig.NetworkMode}} {{range .Mounts}}{{.Source}} {{end}}' "$C")
echo "contenedor $C: $R"
case " $R " in
  *" true "*|*" host "*|*docker.sock*) echo "el contenedor $C es privilegiado, usa el pid o la red del host o monta docker.sock: no"; exit 18 ;;
esac

# 1) Wrapper de sesión (ForceCommand)
cat > "$W" <<'EOF'
#!/bin/bash
# Z4 (9-dic-2026): ForceCommand de agent-web. Solo deja pasar órdenes mientras el certificado
# con el que se ha entrado esté vigente, y las corta (timeout) cuando caduca. Necesita
# ExposeAuthInfo yes. Lo instala z4-alta-agent-web.sh.
set -u
fin=$(awk '$1=="publickey"{print $2, $3; exit}' "${SSH_USER_AUTH:-/nonexistent}" 2>/dev/null |
  TZ=UTC ssh-keygen -Lf /dev/stdin 2>/dev/null | awk '/Valid:/{print $NF}')
if [ -z "$fin" ] || [ "$fin" = "forever" ]; then
  echo "z4: sin certificado con caducidad; fuera" >&2; exit 1
fi
quedan=$(( $(TZ=UTC date -d "$fin" +%s) - $(date +%s) ))
if [ "$quedan" -le 0 ]; then
  echo "z4: certificado caducado (${fin} UTC)" >&2; exit 1
fi
if [ -z "${SSH_ORIGINAL_COMMAND:-}" ]; then
  echo "z4: agent-web no abre shell interactiva; pasa la orden" >&2; exit 1
fi
if [ -z "${XDG_SESSION_ID:-}" ]; then
  echo "z4: sin sesión de logind, no se pueden buscar procesos sobrantes; fuera" >&2; exit 1
fi
# Procesos sobrantes: de agent-web, fuera de esta sesión y de cualquier otra sesión abierta
# (los deja quien usa setsid o nohup y cierra). Se salta solo el gestor de usuario de systemd.
yo=$(id -u)
sobra=$(ps -u "$yo" -o pid=,lsession=,unit=,comm=,etime=,args= 2>/dev/null |
  while read -r pid ses unit comm resto; do
    [ "$ses" = "$XDG_SESSION_ID" ] && continue
    case "$unit $comm" in "user@$yo.service systemd"|"user@$yo.service (sd-pam)") continue ;; esac
    if [ "$ses" != "-" ]; then
      case $(loginctl show-session "$ses" -p State --value 2>/dev/null) in active|online) continue ;; esac
    fi
    echo "$pid $ses $unit $comm $resto"
  done)
if [ -n "$sobra" ]; then
  logger -p auth.warning -t z4-web "procesos sobrantes de agent-web; orden rechazada: ${sobra//$'\n'/ | }"
  printf 'z4: hay procesos de agent-web de sesiones cerradas; no paso la orden (avisa a Carlos):\n%s\n' "$sobra" >&2
  exit 1
fi
logger -t z4-web "caduca ${fin} UTC, quedan ${quedan}s; orden: ${SSH_ORIGINAL_COMMAND}"
exec timeout --kill-after=10 "$quedan" /bin/bash -c "$SSH_ORIGINAL_COMMAND"
EOF

# 2) z4-wp: wp-cli como www-data en el contenedor. Todo lo que va detrás del nombre del
#    contenedor es la orden, así que los argumentos no pueden cambiar ni usuario ni contenedor.
cat > "$WP" <<EOF
#!/bin/bash
# Z4 (9-dic-2026): wp-cli como www-data en el contenedor $C (lo instala z4-alta-agent-web.sh).
logger -t z4-web "z4-wp (\${SUDO_USER:-?}): \$*"
exec /usr/bin/docker exec -i -u www-data $C wp "\$@"
EOF

# 3) z4-wp-copia: copia de la base de datos, sin argumentos. --skip-ssl-verify-server-cert
#    mientras el wp-cli del contenedor sea 2.x (cliente MariaDB 11.4+ frente al certificado
#    autofirmado de MySQL; decisión de Carlos en el mantenimiento de PR). El juego de caracteres,
#    fijo: wp-cli lo averigua con una consulta que falla por lo mismo y avisa.
cat > "$CP" <<EOF
#!/bin/bash
# Z4 (9-dic-2026): copia de la base de datos del contenedor $C (lo instala z4-alta-agent-web.sh).
set -euo pipefail
D=/z4/backups/claude-\$(date +%Y%m%d-%H%M%S)
mkdir -p "\$D"; chmod 700 "\$D"
docker exec -u www-data $C wp db export - --skip-ssl-verify-server-cert --default-character-set=utf8mb4 | gzip > "\$D/db.sql.gz"
n=\$(zcat "\$D/db.sql.gz" | grep -c '^CREATE TABLE')
m=\$(docker exec -u www-data $C wp db tables --all-tables --format=csv | tr ',' '\\n' | grep -c .)
(cd "\$D" && sha256sum db.sql.gz > SHA256SUMS)
logger -t z4-web "z4-wp-copia (\${SUDO_USER:-?}): \$D, tablas \$n/\$m"
echo "\$D \$(du -h "\$D/db.sql.gz" | cut -f1) tablas copia=\$n bd=\$m"
[ "\$n" -gt 0 ] && [ "\$n" -eq "\$m" ] || { echo "ERROR: la copia no cuadra" >&2; exit 1; }
EOF
chown root:root "$W" "$WP" "$CP"; chmod 755 "$W" "$WP" "$CP"
bash -n "$W"; bash -n "$WP"; bash -n "$CP"

# 4) sudo solo para esas dos órdenes (validado antes de instalarlo)
T=$(mktemp)
printf '# Z4 (9-dic-2026): escritura web de Claude; solo con certificado corto (z4-alta-agent-web.sh)\n%s ALL=(root) NOPASSWD: %s, %s\n' "$U" "$WP" "$CP" > "$T"
visudo -cf "$T" >/dev/null
install -o root -g root -m 440 "$T" "$S"; rm -f "$T"
visudo -c >/dev/null

# 5) Usuario
groupadd -g "$N" "$U"
useradd -m -u "$N" -g "$N" -s /bin/bash -c "Claude (escritura web por certificado corto) desde agent-hz498,,," "$U"
chmod 750 "/home/$U"

# 6) sshd: bloque Match y recarga ANTES de crear el principal (sin él no se puede entrar)
cp -p "$F" "$B"
cat >> "$F" <<EOF

# Escritura web de Claude desde agent-hz498 (9-dic-2026): solo con certificado web-<srv> corto.
# Cortar al momento: rm $PR
Match User $U
    AuthorizedKeysFile none
    DisableForwarding yes
    AllowTcpForwarding no
    AllowStreamLocalForwarding no
    AllowAgentForwarding no
    X11Forwarding no
    PermitTunnel no
    PermitTTY no
    ExposeAuthInfo yes
    ForceCommand $W
EOF
if ! sshd -t; then
  cp -p "$B" "$F"
  echo "sshd -t falla: 90-z4-ca.conf restaurado, ssh sin recargar (usuario, sudoers y wrappers quedan; ver Deshacer)"
  exit 13
fi
echo "-- $U:";        sshd -T -C user=$U,host=x,addr=54.38.78.60         | grep -E '^(authorizedkeysfile|disableforwarding|allowtcpforwarding|permittty|exposeauthinfo|forcecommand) '
echo "-- agent-root:"; sshd -T -C user=agent-root,host=x,addr=54.38.78.60 | grep -E '^(forcecommand|exposeauthinfo) ' || true
echo "-- agent:";     sshd -T -C user=agent,host=x,addr=54.38.78.60       | grep -E '^(authorizedkeysfile|forcecommand) ' || true
systemctl reload ssh

# 7) Principal: a partir de aquí se puede entrar con un certificado web-<srv>
printf '%s\n' "$P" > "$PR"
chmod 644 "$PR"

id "$U"
sudo -l -U "$U" | tail -2
stat -c '%a %U:%G %n' "/home/$U" "$PR" "$S" "$W" "$WP" "$CP" "$B"
echo "OK alta $U con principal $P (contenedor $C)"
