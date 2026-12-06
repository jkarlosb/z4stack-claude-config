#!/bin/bash
# Z4 (6-dic-2026): cierre del paso 9 en staging-hz499, después de z4-desinstala-claude.sh retirar.
# - Quita el script de traspaso y su línea de sudo (agent se queda solo con sftp como www-data).
# - Borra /home/agent/traspaso (copia en agent-hz498 y los chats originales en la carpeta de root).
# - Por último, quita el sudo sin contraseña de akuario (akuario tiene contraseña).
# Copias en /root/z4-claude-staging-hz499-20261206. Deshacer: devolver los ficheros a su sitio.
set -euo pipefail
D=/root/z4-claude-staging-hz499-20261206
S=/etc/sudoers.d/z4-agent-sftp
install -d -m 700 "$D"

cp -p "$S" "$D/sudoers-z4-agent-sftp"
T=$(mktemp)
printf '%s\n' 'agent ALL=(www-data) NOPASSWD: /usr/lib/openssh/sftp-server' > "$T"
visudo -cf "$T"
install -m 440 -o root -g root "$T" "$S"
rm -f "$T"
visudo -c >/dev/null && echo "sudoers OK"

if [ -f /usr/local/sbin/z4-traspaso-claude.sh ]; then mv /usr/local/sbin/z4-traspaso-claude.sh "$D/"; fi
rm -rf /home/agent/traspaso

mv /etc/sudoers.d/z4-akuario-nopasswd "$D/sudoers-z4-akuario-nopasswd"
visudo -c >/dev/null && echo "sudoers OK sin z4-akuario-nopasswd"
sudo -l -U agent | tail -2
chmod -R go-rwx "$D"
ls -A "$D"
