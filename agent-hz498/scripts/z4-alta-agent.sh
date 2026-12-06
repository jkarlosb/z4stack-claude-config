#!/bin/bash
# Z4 (6-dic-2026): alta del usuario agent (Claude desde agent-hz498), igual que en staging-hz499.
# Uso (como root): z4-alta-agent.sh <principal>   p. ej. agent-foros
# Deshacer: rm /etc/ssh/principales/agent (corta al momento); entero: restaurar
# 90-z4-ca.conf.bck-20261206, systemctl reload ssh y userdel -r agent.
set -euo pipefail
P=${1:?falta el principal}
F=/etc/ssh/sshd_config.d/90-z4-ca.conf
B=$F.bck-20261206

if getent passwd agent >/dev/null; then echo "agent ya existe"; exit 10; fi
if getent passwd 2002 >/dev/null || getent group 2002 >/dev/null; then echo "uid o gid 2002 ocupado"; exit 11; fi
H=$(find / -xdev \( -uid 2002 -o -gid 2002 \) -print -quit 2>/dev/null || true)
if [ -n "$H" ]; then echo "hay ficheros del uid/gid 2002: $H"; exit 12; fi

cp -p "$F" "$B"
groupadd -g 2002 agent
useradd -m -u 2002 -g 2002 -s /bin/bash -c "Claude desde agent-hz498,,," agent
chmod 750 /home/agent
printf '%s\n' "$P" > /etc/ssh/principales/agent
chmod 644 /etc/ssh/principales/agent

cat >> "$F" <<'EOF'

# Acceso de Claude desde agent-hz498 (6-dic-2026). Cortar al momento: rm /etc/ssh/principales/agent
Match User agent
    AuthorizedKeysFile none
    AllowTcpForwarding no
    AllowAgentForwarding no
    X11Forwarding no
    PermitTunnel no
EOF

if ! sshd -t; then
  cp -p "$B" "$F"
  echo "sshd -t falla: 90-z4-ca.conf restaurado, ssh sin recargar"
  exit 13
fi
echo "-- agent:";   sshd -T -C user=agent,host=x,addr=54.38.78.60   | grep -E '^(authorizedkeysfile|allowtcpforwarding|allowagentforwarding|x11forwarding|permittunnel) '
echo "-- akuario:"; sshd -T -C user=akuario,host=x,addr=54.38.78.60 | grep -E '^(authorizedkeysfile|allowtcpforwarding|allowagentforwarding) '
systemctl reload ssh
id agent
stat -c '%a %U:%G %n' /home/agent /etc/ssh/principales/agent
