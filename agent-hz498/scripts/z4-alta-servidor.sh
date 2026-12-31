#!/bin/bash
# Z4 (10-dic-2026): alta completa del acceso de Claude (agent-hz498) en un servidor que aún no
# tiene nada: CA de usuarios, agent (lectura) y agent-root (root por certificado corto).
# Vale también sin Include en sshd_config (OpenSSH < 8.2, p. ej. Ubuntu 18.04): entonces las
# directivas globales van ARRIBA del sshd_config (antes de cualquier Match) y los Match, al final.
# Uso (como root, con estos ficheros en la misma carpeta):
#   z4-alta-servidor.sh <nombre-corto>     p. ej. diazaparicio → agent-diazaparicio y root-diazaparicio
#   Junto a él: z4-ca-usuarios.pub, z4-alta-agent.sh, z4-alta-agent-root.sh
# Si el servidor usa AllowUsers, añade a agent y agent-root sin quitar a nadie (31-dic-2026).
# Antes, z4-alta-previa.sh (solo lectura).
# Cortar al momento: rm /etc/ssh/principales/agent /etc/ssh/principales/agent-root
# Deshacer entero: cp -p <F>.bck-<fecha>-z4-original <F> && systemctl reload ssh;
#   rm /etc/ssh/z4-ca-usuarios.pub; rm -r /etc/ssh/principales; y el "Deshacer" de las dos altas.
set -euo pipefail
[ "$(id -u)" = 0 ] || { echo "Hay que ejecutarlo como root"; exit 2; }
C=${1:?falta el nombre corto (p. ej. diazaparicio)}
D=$(cd "$(dirname "$0")" && pwd)
CA=/etc/ssh/z4-ca-usuarios.pub
PD=/etc/ssh/principales
SC=/etc/ssh/sshd_config
FECHA=$(date +%Y%m%d-%H%M%S)

for f in z4-ca-usuarios.pub z4-alta-agent.sh z4-alta-agent-root.sh; do
  [ -f "$D/$f" ] || { echo "Falta $D/$f"; exit 2; }
done
ssh-keygen -lf "$D/z4-ca-usuarios.pub"
sshd -t || { echo "sshd -t ya falla antes de tocar nada: no sigo"; exit 3; }
if grep -rqiE '^[[:space:]]*(TrustedUserCAKeys|AuthorizedPrincipalsFile)[[:space:]]' "$SC" /etc/ssh/sshd_config.d 2>/dev/null; then
  echo "Ya hay TrustedUserCAKeys o AuthorizedPrincipalsFile: hay que revisarlo a mano"; exit 4
fi
[ ! -e "$CA" ] || { echo "Ya existe $CA"; exit 4; }

BLOQUE="# Z4: acceso con certificados SSH firmados por la CA de usuarios de Z4 ($FECHA)
TrustedUserCAKeys $CA
AuthorizedPrincipalsFile $PD/%u"

install -o root -g root -m 644 "$D/z4-ca-usuarios.pub" "$CA"
install -d -o root -g root -m 755 "$PD"

if grep -qiE '^[[:space:]]*Include[[:space:]]+/etc/ssh/sshd_config\.d/' "$SC"; then
  F=/etc/ssh/sshd_config.d/90-z4-ca.conf
  [ ! -e "$F" ] || { echo "Ya existe $F"; exit 4; }
  printf '%s\n' "$BLOQUE" > "$F"; chmod 644 "$F"
  deshacer() { rm -f "$F"; }
else
  F=$SC
  O=$SC.bck-$FECHA-z4-original
  cp -p "$SC" "$O"
  { printf '%s\n\n' "$BLOQUE"; cat "$O"; } > "$SC"   # misma inode y permisos; arriba, antes de cualquier Match
  deshacer() { cp -p "$O" "$SC"; }
fi
if ! sshd -t; then
  deshacer; rm -f "$CA"
  echo "sshd -t falla con la CA: deshecho, ssh sin recargar"; exit 5
fi
systemctl reload ssh
echo "OK CA en $F"

export Z4_SSHD_CONF=$F
bash "$D/z4-alta-agent.sh" "agent-$C"
bash "$D/z4-alta-agent-root.sh" "root-$C"

# AllowUsers (31-dic-2026): sshd suma las líneas AllowUsers de todos los ficheros. Solo si ya hay lista:
# ponerla donde no la hay dejaría fuera a los demás.
lista() { sshd -T -C user=akuario,host=x,addr=54.38.78.60 | awk 'tolower($1)=="allowusers"{for(i=2;i<=NF;i++)print $i}' | sort -u; }
ANTES=$(lista)
if [ -n "$ANTES" ] && ! { grep -qx agent <<<"$ANTES" && grep -qx agent-root <<<"$ANTES"; }; then
  OA=$F.bck-$FECHA-allowusers
  cp -p "$F" "$OA"
  { printf '# Z4: usuarios de Claude, sumados a la lista que ya había (%s)\nAllowUsers agent agent-root\n\n' "$FECHA"; cat "$OA"; } > "$F"
  QUIERO=$(printf '%s\nagent\nagent-root\n' "$ANTES" | sort -u)
  if ! sshd -t || [ "$(lista)" != "$QUIERO" ]; then
    cp -p "$OA" "$F"
    echo "AllowUsers no queda como debe: $F restaurado, ssh sin recargar; agent no podrá entrar"; exit 6
  fi
  systemctl reload ssh
  echo "OK AllowUsers: ${QUIERO//$'\n'/ }"
fi

# Lo que podría impedir entrar aunque todo esté bien (solo informa)
echo "-- sshd efectivo para agent y agent-root:"
for u in agent agent-root; do
  sshd -T -C "user=$u,host=x,addr=54.38.78.60" |
    grep -iE '^(port|pubkeyauthentication|trustedusercakeys|authorizedprincipalsfile|allowusers|allowgroups|denyusers|denygroups) ' |
    sed "s/^/$u: /"
done
echo "OK alta completa en $(hostname) para agent-$C y root-$C"
