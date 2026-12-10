#!/bin/bash
# Z4 (8-dic-2026): alta de agent-root, el root de Claude desde agent-hz498 (opción A de la
# arquitectura de acceso). Solo se entra con un certificado root-<srv> que firma Carlos para
# cada tarea (-V +30m…); z4-root-sesion rechaza órdenes nuevas con el certificado caducado
# y, al caducar, systemd cierra la sesión entera (sudo incluido). sudo sin contraseña: la llave es el certificado.
# Uso (como root): z4-alta-agent-root.sh <principal>   p. ej. root-staging
# Cortar al momento: rm /etc/ssh/principales/agent-root
# Deshacer entero: cp -p <F>.bck-<fecha> <F> (90-z4-ca.conf o sshd_config) && systemctl reload ssh;
#   rm /etc/ssh/principales/agent-root /etc/sudoers.d/z4-agent-root /usr/local/sbin/z4-root-sesion;
#   userdel -r agent-root
set -euo pipefail
P=${1:?falta el principal}
U=agent-root
N=2003
F=${Z4_SSHD_CONF:-/etc/ssh/sshd_config.d/90-z4-ca.conf}   # sin Include (OpenSSH < 8.2): /etc/ssh/sshd_config
B=$F.bck-$(date +%Y%m%d-%H%M%S)
S=/etc/sudoers.d/z4-agent-root
W=/usr/local/sbin/z4-root-sesion
PR=/etc/ssh/principales/$U

if getent passwd "$U" >/dev/null; then echo "$U ya existe"; exit 10; fi
if getent passwd "$N" >/dev/null || getent group "$N" >/dev/null; then echo "uid o gid $N ocupado"; exit 11; fi
H=$(find / -xdev \( -uid "$N" -o -gid "$N" \) -print -quit 2>/dev/null || true)
if [ -n "$H" ]; then echo "hay ficheros del uid/gid $N: $H"; exit 12; fi
if grep -q "Match User $U" "$F"; then echo "$F ya tiene el bloque de $U"; exit 14; fi
if [ -e "$PR" ] || [ -e "$S" ] || [ -e "$W" ]; then echo "ya existe $PR, $S o $W"; exit 15; fi

# 1) Wrapper de sesión (ForceCommand)
cat > "$W" <<'EOF'
#!/bin/bash
# Z4 (8-dic-2026): ForceCommand de agent-root. Solo deja pasar órdenes mientras el
# certificado con el que se ha entrado esté vigente, y corta la sesión cuando caduca.
# El corte lo hace root: un temporizador de systemd por hora real (OnCalendar, no OnActiveSec:
# en hz455 el reloj monotónico se atrasó 1 h 38 min), uno por sesión de logind, que ejecuta
# loginctl terminate-session y mata todo el cgroup de la sesión, también lo lanzado con sudo
# o nohup. Solo sobrevive lo lanzado a propósito con systemd-run. Si no se puede armar el
# corte, no deja pasar la orden. Necesita ExposeAuthInfo yes. Lo instala z4-alta-agent-root.sh.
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
  echo "z4: agent-root no abre shell interactiva; pasa la orden" >&2; exit 1
fi
if [ -z "${XDG_SESSION_ID:-}" ]; then
  echo "z4: sin sesión de logind, no se puede garantizar el corte; fuera" >&2; exit 1
fi
t="z4-root-corte-${XDG_SESSION_ID}"
if ! systemctl is-active --quiet "${t}.timer"; then
  # Sin --quiet (10-dic-2026: hz441, systemd 237) y con el error a la vista y en el journal.
  # loginctl: /usr/bin en Ubuntu reciente, /bin en 18.04 (hz441).
  lc=$(command -v loginctl) || { echo "z4: no encuentro loginctl; fuera" >&2; exit 1; }
  if ! err=$(sudo -n systemd-run --unit="$t" --on-calendar="${fin/T/ } UTC" \
      --timer-property=AccuracySec=1s \
      "$lc" terminate-session "$XDG_SESSION_ID" 2>&1 >/dev/null) &&
     ! systemctl is-active --quiet "${t}.timer"; then
    logger -t z4-root "no se ha podido armar el corte (sesión ${XDG_SESSION_ID}): ${err}"
    echo "z4: no se ha podido armar el corte; fuera: ${err}" >&2; exit 1
  fi
fi
logger -t z4-root "caduca ${fin} UTC, quedan ${quedan}s, sesión ${XDG_SESSION_ID}; orden: ${SSH_ORIGINAL_COMMAND}"
exec /bin/bash -c "$SSH_ORIGINAL_COMMAND"
EOF
chown root:root "$W"; chmod 755 "$W"
bash -n "$W"

# 2) sudo sin contraseña (validado antes de instalarlo)
T=$(mktemp)
printf '# Z4 (8-dic-2026): root de Claude; solo se entra con certificado corto (z4-alta-agent-root.sh)\n%s ALL=(ALL:ALL) NOPASSWD: ALL\n' "$U" > "$T"
visudo -cf "$T" >/dev/null
install -o root -g root -m 440 "$T" "$S"; rm -f "$T"
visudo -c >/dev/null

# 3) Usuario
groupadd -g "$N" "$U"
useradd -m -u "$N" -g "$N" -s /bin/bash -c "Claude (root por certificado corto) desde agent-hz498,,," "$U"
chmod 750 "/home/$U"

# 4) sshd: bloque Match y recarga ANTES de crear el principal (sin él no se puede entrar)
cp -p "$F" "$B"
cat >> "$F" <<EOF

# Root de Claude desde agent-hz498 (8-dic-2026): solo con certificado root-<srv> corto.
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
  echo "sshd -t falla: $F restaurado, ssh sin recargar (usuario, sudoers y wrapper quedan; ver Deshacer)"
  exit 13
fi
echo "-- $U:";      sshd -T -C user=$U,host=x,addr=54.38.78.60     | grep -E '^(authorizedkeysfile|disableforwarding|allowtcpforwarding|allowstreamlocalforwarding|permittunnel|permittty|exposeauthinfo|forcecommand) '
echo "-- agent:";   sshd -T -C user=agent,host=x,addr=54.38.78.60   | grep -E '^(authorizedkeysfile|allowtcpforwarding|permittty|forcecommand) ' || true
echo "-- akuario:"; sshd -T -C user=akuario,host=x,addr=54.38.78.60 | grep -E '^(authorizedkeysfile|forcecommand|exposeauthinfo) ' || true
systemctl reload ssh

# 5) Principal: a partir de aquí se puede entrar con un certificado root-<srv>
printf '%s\n' "$P" > "$PR"
chmod 644 "$PR"

id "$U"
stat -c '%a %U:%G %n' "/home/$U" "$PR" "$S" "$W" "$B"
echo "OK alta $U con principal $P"
