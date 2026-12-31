#!/bin/bash
# Z4 (31-dic-2026): alta de agent-web (el usuario estándar de Claude) en foros-hz470, para phpBB. OK de Carlos a prepararlo
# el 31-dic-2026. Es la versión para foros de z4-alta-agent-web.sh, que es para WordPress (z4-wp).
# Solo se entra con un certificado web-foros corto que firma Carlos (z4-firma). sudo para UNA orden fija, de root:
#   z4-foro-lista esquema|peticiones|nicks|personas   = solo lee; lo privado va a /root/z4-bajas-foros/ (700)
# La orden que hace las bajas se instalará aparte, con otro OK, y no tendrá ninguna opción de borrar mensajes.
# La sesión (z4-web-sesion: caducidad, sin shell, procesos sobrantes) se saca de z4-alta-agent-web.sh, para no tener dos.
# Uso (como root), con los tres ficheros en la misma carpeta de root:
#   z4-alta-agent-web-foros.sh       (necesita al lado z4-alta-agent-web.sh y z4-foro-lista)
# Cortar al momento: rm /etc/ssh/principales/agent-web
# Deshacer entero: cp -p 90-z4-ca.conf.bck-<fecha> 90-z4-ca.conf && systemctl reload ssh;
#   rm /etc/ssh/principales/agent-web /etc/sudoers.d/z4-agent-web /usr/local/sbin/z4-web-sesion \
#      /usr/local/sbin/z4-foro-lista; userdel -r agent-web
set -euo pipefail
P=web-foros
U=agent-web
N=2004
AQUI=$(cd "$(dirname "$0")" && pwd)
F=/etc/ssh/sshd_config.d/90-z4-ca.conf
B=$F.bck-$(date +%Y%m%d-%H%M%S)
S=/etc/sudoers.d/z4-agent-web
W=/usr/local/sbin/z4-web-sesion
L=/usr/local/sbin/z4-foro-lista
PR=/etc/ssh/principales/$U

# 0) Todo lo que puede fallar, antes de cambiar nada
[ "$(id -u)" -eq 0 ] || { echo "hay que ejecutarlo como root"; exit 1; }
for x in z4-foro-lista z4-alta-agent-web.sh; do [ -f "$AQUI/$x" ] || { echo "falta $AQUI/$x"; exit 2; }; done
if getent passwd "$U" >/dev/null; then echo "$U ya existe"; exit 10; fi
if getent passwd "$N" >/dev/null || getent group "$N" >/dev/null; then echo "uid o gid $N ocupado"; exit 11; fi
H=$(find / -xdev \( -uid "$N" -o -gid "$N" \) -print -quit 2>/dev/null || true)
if [ -n "$H" ]; then echo "hay ficheros del uid/gid $N: $H"; exit 12; fi
if grep -q "Match User $U" "$F"; then echo "$F ya tiene el bloque de $U"; exit 14; fi
for x in "$PR" "$S" "$W" "$L"; do if [ -e "$x" ]; then echo "ya existe $x"; exit 15; fi; done
docker inspect -f '{{.State.Running}}' ipadforos-mysql-1 | grep -qx true || { echo "ipadforos-mysql-1 no está en marcha"; exit 16; }
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
awk '/^cat > "\$W" <<.EOF.$/{d=1; next} d && /^EOF$/{exit} d' "$AQUI/z4-alta-agent-web.sh" > "$T/sesion"
if ! head -1 "$T/sesion" | grep -qx '#!/bin/bash' || ! tail -1 "$T/sesion" | grep -q '^exec timeout ' || ! bash -n "$T/sesion"; then
  echo "no he podido sacar z4-web-sesion de z4-alta-agent-web.sh"; exit 17
fi
python3 -I -c 'import sys; compile(open(sys.argv[1], encoding="utf-8").read(), sys.argv[1], "exec")' "$AQUI/z4-foro-lista"
printf '# Z4 (31-dic-2026): estándar de Claude en foros; solo con certificado corto (z4-alta-agent-web-foros.sh)\n%s ALL=(root) NOPASSWD: %s\n' "$U" "$L" > "$T/sudoers"
visudo -cf "$T/sudoers" >/dev/null

# 1) Las dos órdenes de root y sudo solo para el listado
install -o root -g root -m 755 "$T/sesion" "$W"
install -o root -g root -m 755 "$AQUI/z4-foro-lista" "$L"
install -o root -g root -m 440 "$T/sudoers" "$S"
visudo -c >/dev/null

# 2) Usuario
groupadd -g "$N" "$U"
useradd -m -u "$N" -g "$N" -s /bin/bash -c "Claude (estandar por certificado corto) desde agent-hz498,,," "$U"
chmod 750 "/home/$U"

# 3) sshd: bloque Match y recarga ANTES de crear el principal (sin él no se puede entrar)
cp -p "$F" "$B"
cat >> "$F" <<EOF

# Usuario estándar de Claude desde agent-hz498 (31-dic-2026): solo con certificado $P corto.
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
  echo "sshd -t falla: 90-z4-ca.conf restaurado, ssh sin recargar (usuario, sudoers y órdenes quedan; ver Deshacer)"
  exit 13
fi
for x in "$U" agent-root agent; do
  echo "-- $x:"; sshd -T -C "user=$x,host=x,addr=54.38.78.60" | grep -E '^(authorizedkeysfile|disableforwarding|permittty|exposeauthinfo|forcecommand) ' || true
done
systemctl reload ssh

# 4) Principal: a partir de aquí se puede entrar con un certificado web-foros
printf '%s\n' "$P" > "$PR"
chmod 644 "$PR"

id "$U"
sudo -l -U "$U" | tail -2
stat -c '%a %U:%G %n' "/home/$U" "$PR" "$S" "$W" "$L" "$B"
echo "OK alta $U con principal $P"
