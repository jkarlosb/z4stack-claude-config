#!/bin/bash
# Z4 (8-dic-2026): baja de un usuario humano (regla O del global): bloquear la cuenta,
# quitarle sudo (grupo y sudoers.d) y docker y vaciar sus authorized_keys, con copia antes.
# No borra el usuario ni sus ficheros (evita uids huérfanos) ni toca procesos de contenedores.
# Uso (como root): z4-bloquea-usuario.sh <usuario>
# Deshacer: ver el fichero DESHACER.txt dentro de la copia (/root/z4-baja-<usuario>-<fecha>/).
set -euo pipefail
U=${1:?falta el usuario}
getent passwd "$U" >/dev/null || { echo "$U no existe"; exit 10; }
[ "$(id -u "$U")" -ge 1000 ] || { echo "$U es de sistema; no"; exit 11; }
case "$U" in akuario|agent|agent-root|root) echo "$U no se bloquea con esto"; exit 12;; esac
if who | awk '{print $1}' | grep -qx "$U"; then echo "$U tiene sesión abierta; para"; exit 13; fi

C=/root/z4-baja-$U-$(date +%Y%m%d-%H%M%S)
H=$(getent passwd "$U" | cut -d: -f6)
mkdir -m 700 "$C"
cp -p /etc/shadow /etc/group /etc/gshadow "$C"/
[ -d /etc/sudoers.d ] && cp -a /etc/sudoers.d "$C"/sudoers.d
for f in "$H"/.ssh/authorized_keys*; do [ -e "$f" ] && cp -p "$f" "$C"/; done
id "$U" > "$C/id-antes.txt"
GA=$(id -nG "$U")

# 1) Cuenta: contraseña bloqueada y cuenta caducada (corta también llaves, cron y su)
usermod -L -e 1 "$U"
# 2) Grupos con privilegios
for g in sudo docker adm lxd; do
  if id -nG "$U" | tr ' ' '\n' | grep -qx "$g"; then gpasswd -d "$U" "$g" >/dev/null; echo "fuera de $g"; fi
done
# 3) sudoers.d: quitar solo las líneas que empiezan por el usuario, validando antes
for f in /etc/sudoers.d/*; do
  [ -f "$f" ] || continue
  if grep -qE "^\s*$U\s" "$f"; then
    T=$(mktemp); grep -vE "^\s*$U\s" "$f" > "$T"
    visudo -cf "$T" >/dev/null
    cat "$T" > "$f"; rm -f "$T"; echo "quitado de $f"
  fi
done
visudo -c >/dev/null
# 4) Llaves: vaciar (el fichero se queda, con su dueño y modo)
for f in "$H"/.ssh/authorized_keys*; do [ -e "$f" ] && : > "$f" && echo "vaciado $f"; done

cat > "$C/DESHACER.txt" <<EOF
# Deshacer la baja de $U (copia hecha el $(date -u +%FT%TZ)):
usermod -U -e '' $U
for g in $GA; do gpasswd -a $U "\$g"; done
cp -p $C/sudoers.d/* /etc/sudoers.d/ && visudo -c
cp -p $C/authorized_keys* $H/.ssh/ 2>/dev/null || true
EOF
chmod 600 "$C/DESHACER.txt"

echo "-- después:"; id "$U"
echo "passwd: $(passwd -S "$U" | awk '{print $2}')  caduca: $(chage -l "$U" | awk -F': ' '/Account expires/{print $2}')"
echo "sudo -l: $(sudo -l -U "$U" 2>&1 | tail -1)"
echo "copia y deshacer: $C"
