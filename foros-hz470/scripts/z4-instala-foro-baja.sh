#!/bin/bash
# Z4 (31-dic-2026): instala en foros-hz470 z4-foro-baja (las bajas de usuarios) y la versión nueva de z4-foro-lista.
# Permiso para agent-web solo de cinco órdenes: prueba, copia, hacer, comprueba y deshacer. «cifra» la lanza Carlos con sudo
# y «caduca», el cron de cada día (borra las copias de trabajo a los 7 días y las cifradas a los 3 años; vuelve solo tras reiniciar).
# No toca ningún foro ni reinicia nada. Uso, como root: z4-instala-foro-baja.sh, con z4-foro-baja y z4-foro-lista al lado.
# Deshacer: rm /usr/local/sbin/z4-foro-baja /etc/cron.d/z4-foro-baja, y poner en su sitio las copias que dice al terminar.
set -euo pipefail
AQUI=$(cd "$(dirname "$0")" && pwd)
D=${Z4_PRUEBA:-}
SBIN=$D/usr/local/sbin
S=$D/etc/sudoers.d/z4-agent-web
C=$D/etc/cron.d/z4-foro-baja
B=bck-$(date +%Y%m%d-%H%M%S)

# 0) Todo lo que puede fallar, antes de cambiar nada
[ "$(id -u)" -eq 0 ] || [ -n "$D" ] || { echo "hay que ejecutarlo como root"; exit 1; }
for x in z4-foro-baja z4-foro-lista; do
  [ -f "$AQUI/$x" ] || { echo "falta $AQUI/$x"; exit 2; }
  python3 -I -c 'import sys; compile(open(sys.argv[1], encoding="utf-8").read(), sys.argv[1], "exec")' "$AQUI/$x"
done
for x in "$SBIN/z4-foro-lista" "$S"; do [ -f "$x" ] || { echo "falta $x: antes, z4-alta-agent-web-foros.sh"; exit 3; }; done
for x in /usr/bin/gpg /usr/bin/gpgconf /usr/bin/zcat /usr/bin/tail /usr/bin/nice /usr/bin/gzip /usr/bin/grep; do
  [ -x "$x" ] || { echo "falta $x"; exit 4; }
done
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
{
  echo "# Z4 (31-dic-2026): estándar de Claude en foros; solo con certificado corto (z4-instala-foro-baja.sh)"
  printf 'agent-web ALL=(root) NOPASSWD: /usr/local/sbin/z4-foro-lista'
  for x in prueba copia hacer comprueba deshacer; do printf ', /usr/local/sbin/z4-foro-baja %s' "$x"; done
  echo
} > "$T/sudoers"
visudo -cf "$T/sudoers" >/dev/null
printf '# Z4 (31-dic-2026): borra las copias caducadas de las bajas de los foros\n17 4 * * * root /usr/local/sbin/z4-foro-baja caduca\n' > "$T/cron"

# 1) Copias de lo que se cambia, fuera de sudoers.d y de sbin
G=$D/root/z4-instala-foro-baja-$B
mkdir -m 700 "$G"
cp -p "$SBIN/z4-foro-lista" "$G/z4-foro-lista"
cp -p "$S" "$G/z4-agent-web"
if [ -e "$SBIN/z4-foro-baja" ]; then cp -p "$SBIN/z4-foro-baja" "$G/z4-foro-baja"; fi

# 2) Instalar
dueno=(-o root -g root); [ -z "$D" ] || dueno=()
install "${dueno[@]}" -m 755 "$AQUI/z4-foro-lista" "$SBIN/z4-foro-lista"
install "${dueno[@]}" -m 755 "$AQUI/z4-foro-baja" "$SBIN/z4-foro-baja"
install "${dueno[@]}" -m 644 "$T/cron" "$C"
install "${dueno[@]}" -m 440 "$T/sudoers" "$S"
if [ -z "$D" ] && ! visudo -c >/dev/null; then
  cp -p "$G/z4-agent-web" "$S"; echo "visudo falla: sudoers restaurado"; exit 5
fi
stat -c '%a %U:%G %n' "$SBIN/z4-foro-lista" "$SBIN/z4-foro-baja" "$S" "$C"
echo "OK. Copias de lo anterior: $G"
