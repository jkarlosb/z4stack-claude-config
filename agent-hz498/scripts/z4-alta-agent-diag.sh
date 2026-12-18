#!/bin/bash
# Z4 (18-dic-2026): alta de agent-diag, la lectura de Claude SIN shell (decisión de Carlos del
# 12-dic-2026 para pr-prnoticias-hz492; OK a montarlo del 17-dic). Solo puede ejecutar el script
# fijo z4-diag-lectura (con sudo solo para él), forzado por sshd con z4-diag-sesion:
#   ssh <srv>-diag resumen | mysql | nginx [min] | php [min] | updraft | todo [min]
# Sin túneles, pty ni agente. Se entra con un certificado agent-diag-<srv> (largo, como el de agent;
# con ese nombre lo firma z4-firma sin cambios, y el permit-pty que añade lo anula PermitTTY no).
# Si el servidor aún no confía en la CA de Z4, la pone (como z4-alta-servidor.sh) y nada más:
# no crea agent ni agent-root. Con AuthorizedPrincipalsFile por usuario, la CA solo abre a los
# usuarios que tengan fichero en /etc/ssh/principales (aquí, solo agent-diag).
# Uso (como root, con z4-diag-lectura y z4-ca-usuarios.pub en la misma carpeta):
#   z4-alta-agent-diag.sh <principal>    p. ej. agent-diag-staging, agent-diag-pr
# Cortar al momento: rm /etc/ssh/principales/agent-diag
# Deshacer entero: cp -p <F>.bck-<fecha> <F> && systemctl reload ssh (si puso la CA: rm <F> si era
#   90-z4-ca.conf nuevo, rm /etc/ssh/z4-ca-usuarios.pub, rmdir /etc/ssh/principales);
#   rm /etc/ssh/principales/agent-diag /etc/sudoers.d/z4-agent-diag /usr/local/sbin/z4-diag-sesion \
#      /usr/local/sbin/z4-diag-lectura; userdel -r agent-diag
set -euo pipefail
[ "$(id -u)" = 0 ] || { echo "Hay que ejecutarlo como root"; exit 2; }
P=${1:?falta el principal (agent-diag-<srv>)}
D=$(cd "$(dirname "$0")" && pwd)
U=agent-diag
N=2005
SC=/etc/ssh/sshd_config
CA=/etc/ssh/z4-ca-usuarios.pub
PD=/etc/ssh/principales
PR=$PD/$U
S=/etc/sudoers.d/z4-agent-diag
W=/usr/local/sbin/z4-diag-sesion
L=/usr/local/sbin/z4-diag-lectura
FECHA=$(date +%Y%m%d-%H%M%S)

case $P in agent-diag-*) ;; *) echo "principal raro: $P (se espera agent-diag-<srv>)"; exit 16 ;; esac
[ -f "$D/z4-diag-lectura" ] || { echo "falta $D/z4-diag-lectura"; exit 2; }
bash -n "$D/z4-diag-lectura"
if getent passwd "$U" >/dev/null; then echo "$U ya existe"; exit 10; fi
if getent passwd "$N" >/dev/null || getent group "$N" >/dev/null; then echo "uid o gid $N ocupado"; exit 11; fi
H=$(find / -xdev \( -uid "$N" -o -gid "$N" \) -print -quit 2>/dev/null || true)
if [ -n "$H" ]; then echo "hay ficheros del uid/gid $N: $H"; exit 12; fi
if [ -e "$PR" ] || [ -e "$S" ] || [ -e "$W" ] || [ -e "$L" ]; then echo "ya existe $PR, $S, $W o $L"; exit 15; fi
sshd -t || { echo "sshd -t ya falla antes de tocar nada: no sigo"; exit 3; }

# 0) CA de Z4: si ya está, se usa su fichero; si no, se pone (90-z4-ca.conf o arriba del sshd_config)
# Solo lo que lee sshd: sshd_config y los *.conf (no las copias .bck-*; staging-hz499, 18-dic-2026).
CAF=$(grep -liE '^[[:space:]]*TrustedUserCAKeys[[:space:]]' "$SC" /etc/ssh/sshd_config.d/*.conf 2>/dev/null | head -n 1 || true)
PUSO_CA=""
if [ -n "$CAF" ]; then
  F=$CAF
  # A una variable y sin grep -q: con pipefail, grep -q corta la tubería y sshd -T «falla» (18-dic-2026)
  APF=$(sshd -T -C "user=$U,host=x,addr=54.38.78.60" | awk '$1 == "authorizedprincipalsfile" {print $2}')
  [ "$APF" = "$PD/%u" ] ||
    { echo "Hay CA en $F pero AuthorizedPrincipalsFile no es $PD/%u: revisarlo a mano"; exit 4; }
  install -d -o root -g root -m 755 "$PD"
  echo "CA ya configurada en $F"
else
  [ -f "$D/z4-ca-usuarios.pub" ] || { echo "falta $D/z4-ca-usuarios.pub (el servidor aún no tiene la CA)"; exit 2; }
  [ ! -e "$CA" ] || { echo "Ya existe $CA sin TrustedUserCAKeys: revisarlo a mano"; exit 4; }
  ssh-keygen -lf "$D/z4-ca-usuarios.pub"
  BLOQUE="# Z4: acceso con certificados SSH firmados por la CA de usuarios de Z4 ($FECHA)
TrustedUserCAKeys $CA
AuthorizedPrincipalsFile $PD/%u"
  install -o root -g root -m 644 "$D/z4-ca-usuarios.pub" "$CA"
  install -d -o root -g root -m 755 "$PD"
  if grep -qiE '^[[:space:]]*Include[[:space:]]+/etc/ssh/sshd_config\.d/' "$SC"; then
    F=/etc/ssh/sshd_config.d/90-z4-ca.conf
    [ ! -e "$F" ] || { echo "Ya existe $F"; exit 4; }
    printf '%s\n' "$BLOQUE" > "$F"; chmod 644 "$F"
  else
    F=$SC
    cp -p "$SC" "$SC.bck-$FECHA-z4-original"
    { printf '%s\n\n' "$BLOQUE"; cat "$SC.bck-$FECHA-z4-original"; } > "$SC"
  fi
  PUSO_CA="CA puesta en $F"
fi
B=$F.bck-$FECHA
cp -p "$F" "$B"

# 1) Script fijo de diagnóstico y ForceCommand
install -o root -g root -m 755 "$D/z4-diag-lectura" "$L"
cat > "$W" <<'EOF'
#!/bin/bash
# Z4 (18-dic-2026): ForceCommand de agent-diag (lo instala z4-alta-agent-diag.sh). Solo deja
# pasar «<orden> [minutos]» con palabras de una lista cerrada; lo demás, fuera. Sin shell.
set -u
o=${SSH_ORIGINAL_COMMAND:-}
if ! [[ $o =~ ^(resumen|mysql|nginx|php|updraft|todo)( [0-9]{1,4})?$ ]]; then
  logger -t z4-diag "rechazada: ${o:0:200}"
  echo "z4: agent-diag solo acepta: resumen | mysql | nginx [min] | php [min] | updraft | todo [min]" >&2
  exit 1
fi
logger -t z4-diag "orden: $o"
# shellcheck disable=SC2086  # $o ya validado: una o dos palabras sin caracteres raros
exec sudo -n /usr/local/sbin/z4-diag-lectura $o
EOF
chown root:root "$W"; chmod 755 "$W"
bash -n "$W"

# 2) sudo solo para el script fijo (validado antes de instalarlo)
T=$(mktemp)
printf '# Z4 (18-dic-2026): diagnóstico de solo lectura de Claude (z4-alta-agent-diag.sh)\n%s ALL=(root) NOPASSWD: %s\n' "$U" "$L" > "$T"
visudo -cf "$T" >/dev/null
install -o root -g root -m 440 "$T" "$S"; rm -f "$T"
visudo -c >/dev/null

# 3) Usuario (shell bash: sshd ejecuta el ForceCommand con ella)
groupadd -g "$N" "$U"
useradd -m -u "$N" -g "$N" -s /bin/bash -c "Claude (diagnóstico sin shell) desde agent-hz498,,," "$U"
chmod 750 "/home/$U"

# 4) sshd: bloque Match y recarga ANTES de crear el principal (sin él no se puede entrar)
cat >> "$F" <<EOF

# Diagnóstico de Claude desde agent-hz498 (18-dic-2026): solo el script fijo z4-diag-lectura.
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
    ForceCommand $W
EOF
if ! sshd -t; then
  cp -p "$B" "$F"
  echo "sshd -t falla: $F restaurado, ssh sin recargar (usuario, sudoers y scripts quedan; ver Deshacer)"
  exit 13
fi
echo "-- $U:"; sshd -T -C user=$U,host=x,addr=54.38.78.60 |
  grep -E '^(port|authorizedkeysfile|disableforwarding|allowtcpforwarding|permittty|forcecommand|trustedusercakeys|authorizedprincipalsfile|allowusers|allowgroups|denyusers|denygroups) '
systemctl reload ssh

# 5) Principal: a partir de aquí se puede entrar con un certificado agent-diag-<srv>
printf '%s\n' "$P" > "$PR"
chmod 644 "$PR"

# 6) Comprobaciones como agent-diag, sin ssh
sudo -l -U "$U" | tail -n 1
SSH_ORIGINAL_COMMAND="updraft" sudo -u "$U" --preserve-env=SSH_ORIGINAL_COMMAND "$W" >/dev/null && echo "agent-diag ejecuta z4-diag-lectura"
if SSH_ORIGINAL_COMMAND="nginx 5; id" sudo -u "$U" --preserve-env=SSH_ORIGINAL_COMMAND "$W" >/dev/null 2>&1; then
  echo "ERROR: z4-diag-sesion acepta órdenes raras"; exit 17
fi
echo "z4-diag-sesion rechaza órdenes raras"
AU=$(sshd -T -C user=$U,host=x,addr=54.38.78.60 | awk '$1 == "allowusers" {print $2}')
if [ -n "$AU" ] && ! grep -qx "$U" <<< "$AU"; then
  echo "AVISO: hay AllowUsers y no incluye $U: añadirlo a mano (A.4) o no podrá entrar"
fi
id "$U"
stat -c '%a %U:%G %n' "/home/$U" "$PR" "$S" "$W" "$L" "$B"
echo "OK alta $U con principal $P${PUSO_CA:+ ($PUSO_CA)}"
