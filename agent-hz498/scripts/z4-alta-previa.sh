#!/bin/bash
# Z4 (30-dic-2026): comprobación antes de z4-alta-servidor.sh en un servidor viejo. SOLO LECTURA.
# Uso (como root): z4-alta-previa.sh      Sale con 0 si se puede seguir; si no, dice por qué y no se sigue.
# Por qué: con el disco lleno, reescribir sshd_config puede dejarlo vacío (en pr-elcorreodelorinoco-hz442
# le pasó a wp-config.php el 18-feb-2025).
# 31-dic-2026: AllowUsers ya no para (z4-alta-servidor.sh añade a agent y agent-root); paran DenyUsers, AllowGroups
# y DenyGroups. Además mira órdenes que faltan, la contraseña de root y, en Proxmox, la lista de máquinas.
set -uo pipefail
MIN_KB=512000
YAGO=O8gAAxPWoW/WQVbWI8Q3b/1orEfpTrocQB/AbqgjFMg

principal() {
  local mal=0 libre limites u f
  [ "$(id -u)" = 0 ] || { echo "PARO: hay que ejecutarlo como root"; return 2; }
  echo "== Sistema"; sed -n 's/^PRETTY_NAME=//p' /etc/os-release; uptime
  echo "== Disco"; df -h /etc
  libre=$(df -Pk /etc | awk 'NR==2{print $4}')
  case $libre in
    ''|*[!0-9]*) echo "PARO: no sé leer el espacio libre"; mal=1 ;;
    *) [ "$libre" -ge "$MIN_KB" ] || { echo "PARO: quedan $((libre/1024)) MB libres y hacen falta 500"; mal=1; } ;;
  esac
  echo "== SSH"
  sshd -t || { echo "PARO: sshd -t ya falla"; mal=1; }
  limites=$(sshd -T -C user=akuario,host=x,addr=54.38.78.60 2>/dev/null | grep -iE '^(allow|deny)(users|groups) ' || true)
  if grep -qviE '^(allowusers |$)' <<<"$limites"; then echo "PARO: hay DenyUsers, AllowGroups o DenyGroups"; mal=1; fi
  [ -z "$limites" ] || echo "$limites"
  sshd -T -C user=akuario,host=x,addr=54.38.78.60 2>/dev/null | grep -iE '^(port|permitrootlogin|passwordauthentication|permitemptypasswords|allowtcpforwarding) ' || true
  for u in sudo visudo ssh-keygen systemd-run loginctl; do
    command -v "$u" >/dev/null || { echo "PARO: falta $u"; mal=1; }
  done
  for u in agent agent-root 2002 2003; do
    if getent passwd "$u" >/dev/null; then echo "PARO: ya existe el usuario $u"; mal=1; fi
  done
  echo "== Usuarios que pueden entrar"
  getent passwd | awk -F: '($3>=1000||$3==0)&&$7!~/(nologin|false)$/{print $1" (uid "$3")"}'
  echo "sudo: $(getent group sudo | cut -d: -f4)   docker: $(getent group docker | cut -d: -f4)"
  echo "root: $(passwd -S root 2>/dev/null | awk '{print $2}')   (L bloqueada, P con contraseña, NP sin contraseña)"
  if command -v qm >/dev/null; then echo "== Máquinas de Proxmox"; qm list; fi
  echo "== Llaves (huella y comentario)"
  while IFS= read -r f; do
    echo "$f"; ssh-keygen -lf "$f" 2>/dev/null | sed "s#.*$YAGO.*#& <-- LLAVE DE YAGO#; s/^/   /"
  done < <(find / -xdev -name 'authorized_keys*' -type f 2>/dev/null)
  if [ "$mal" = 0 ]; then echo "PREVIA OK: se puede seguir"; else echo "NO SE SIGUE: no se ha cambiado nada"; fi
  return "$mal"
}
if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi
