#!/bin/bash
# Z4 (8-dic-2026): auditd según el Protocolo de alta de servidores, apartado A.7 (reglas del
# protocolo de auditd de 06/2024 adaptadas) más las rutas del acceso de Claude (apartado C) y,
# si existe, /z4/web/config (apartado B, z4stack). Ubuntu 22.04 (jammy) y 26.04 (resolute), versión fija
# (13-dic-2026: resolute, en iap-hz512).
# Solo vigila las rutas que existen (o cuyo padre existe); las que no, las dice al final.
# Termina con -e 2: reglas inmutables hasta el próximo reinicio (la primera carga no lo necesita).
# Uso (como root): z4-auditd.sh            Desde hz498: ssh <srv>-root 'sudo -n bash -s' < z4-auditd.sh
# Deshacer: ver DESHACER.txt en la copia (/root/z4-auditd-<fecha>/).
set -euo pipefail
R=/etc/audit/rules.d/audit.rules
CF=/etc/audit/auditd.conf
C=/root/z4-auditd-$(date +%Y%m%d-%H%M%S)

. /etc/os-release
case "$VERSION_CODENAME" in
  jammy)    V=1:3.0.7-1build1;     LIB=libauparse0 ;;     # 22.04
  resolute) V=1:4.1.2-1ubuntu0.1;  LIB=libauparse0t64 ;;  # 26.04 (libaudit1 ya viene en esta versión)
  *) echo "solo para jammy o resolute (hay $VERSION_CODENAME)"; exit 10 ;;
esac
if command -v auditctl >/dev/null && auditctl -s 2>/dev/null | grep -qx 'enabled 2'; then
  echo "auditd ya está con -e 2: los cambios de reglas solo entran al reiniciar; no toco nada"; exit 11
fi
for p in auditd audispd-plugins "$LIB"; do
  c=$(apt-cache policy "$p" | awk '/Candidate:/{print $2}')
  apt-cache madison "$p" | awk '{print $3}' | grep -qx "$V" || { echo "$p $V no está en apt (candidato: $c)"; exit 12; }
done

mkdir -m 700 "$C"
dpkg-query -W -f='${Package} ${Version}\n' auditd audispd-plugins "$LIB" > "$C/paquetes-antes.txt" 2>&1 || true

# 1) Paquetes, versión fija; sin recomendados. libauparse0 también fijo: si no, apt coge la de
#    jammy-updates, que exige actualizar libaudit1 (la usan sudo, sshd y systemd) y falla.
DEBIAN_FRONTEND=noninteractive apt-get install -y -q --no-install-recommends \
  "auditd=$V" "audispd-plugins=$V" "$LIB=$V"
cp -p "$CF" "$R" "$C"/

# 2) Rotación: 50 MB x 5 = 250 MB como mucho
sed -i -E 's/^max_log_file *=.*/max_log_file = 50/; s/^num_logs *=.*/num_logs = 5/' "$CF"
if ! grep -qx 'max_log_file = 50' "$CF" || ! grep -qx 'num_logs = 5' "$CF"; then echo "no se pudo fijar la rotación"; exit 13; fi
grep -qx 'max_log_file_action = ROTATE' "$CF" || echo "AVISO: max_log_file_action no es ROTATE"

# 3) Reglas
omitidas=()
w() { # w <ruta> <clave>: vigila escritura y cambios de atributos si la ruta o su padre existen
  if [ -e "$1" ] || { [ "${1%/}" = "$1" ] && [ -d "$(dirname "$1")" ]; }; then
    echo "-w $1 -p wa -k $2"
  else
    omitidas+=("$1"); fi
}
{
  echo "## Z4 $(date +%F): Protocolo de alta de servidores, A.7 (+ B y C). Lo genera z4-auditd.sh."
  echo "-D"
  echo "-b 8192"
  echo "--backlog_wait_time 60000"
  echo "-f 1"
  echo "## Toda orden ejecutada (también las de agent-root: auid=agent-root)"
  echo "-a always,exit -F arch=b64 -S execve -k exec_commands"
  echo "-a always,exit -F arch=b32 -S execve -k exec_commands"
  echo "## Usuarios y sudo"
  w /etc/passwd passwd_changes;   w /etc/shadow shadow_changes
  w /etc/group group_changes;     w /etc/gshadow gshadow_changes
  w /etc/sudoers sudoers_changes; w /etc/sudoers.d/ sudoers_changes
  echo "## Red"
  w /etc/hosts hosts_changes;     w /etc/resolv.conf resolv_changes
  w /etc/hostname hostname_changes; w /etc/netplan/ network_changes
  w /etc/cloud/cloud.cfg.d/ cloud_init_changes
  echo "## root"
  w /root/.bashrc root_bashrc_changes; w /root/.profile root_profile_changes
  echo "## auditd y SSH"
  w "$CF" auditd_conf_changes;    w /etc/audit/rules.d/ audit_rules_changes
  w /etc/ssh/sshd_config sshd_config_changes; w /etc/ssh/sshd_config.d/ sshd_config_changes
  echo "## Acceso por certificados (CA, principales y ForceCommand de agent-root)"
  w /etc/ssh/z4-ca-usuarios.pub ssh_access_changes; w /etc/ssh/principales/ ssh_access_changes
  w /usr/local/sbin/z4-root-sesion ssh_access_changes
  [ -e /usr/local/sbin/z4-web-sesion ] && { w /usr/local/sbin/z4-web-sesion ssh_access_changes; w /usr/local/sbin/z4-wp ssh_access_changes; w /usr/local/sbin/z4-wp-copia ssh_access_changes; }
  echo "## cron"
  w /etc/crontab cron_changes; w /etc/cron.d/ cron_changes; w /var/spool/cron/crontabs/ cron_changes
  echo "## z4stack"
  [ -d /z4/web/config ] && w /z4/web/config carpeta_config_z4_changes
  echo "## Inmutables hasta reiniciar"
  echo "-e 2"
} > "$R.z4nuevo"
chmod 640 "$R.z4nuevo"
mv "$R.z4nuevo" "$R"

cat > "$C/DESHACER.txt" <<EOF
Las reglas ya cargadas (-e 2) no se pueden quitar sin reiniciar. Para volver a como estaba:
  cp -p $C/$(basename "$R") $R && cp -p $C/$(basename "$CF") $CF
  apt-get purge -y auditd audispd-plugins   # solo si antes no estaban (ver paquetes-antes.txt)
  y reiniciar cuando se pueda (hasta entonces el kernel sigue registrando las órdenes).
EOF

# 4) Cargar: primero la configuración del demonio, después las reglas (la última es -e 2)
auditctl --signal reload 2>/dev/null || kill -HUP "$(pidof auditd)"
augenrules --load
sleep 1
echo "== estado"; auditctl -s | grep -E '^(enabled|failure|backlog_limit|lost) '
echo "== reglas cargadas: $(auditctl -l | wc -l)"
auditctl -s | grep -qx 'enabled 2' || { echo "ERROR: no ha quedado en enabled 2"; exit 14; }
awk '/^(max_log_file|num_logs|max_log_file_action) /' "$CF"
[ ${#omitidas[@]} -eq 0 ] || echo "Omitidas (no existen): ${omitidas[*]}"
echo "Copia y DESHACER: $C"
