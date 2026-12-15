#!/bin/bash
# z4-tunel-chrome.sh — deja que la VM de UTM del Mac de Carlos (Chrome para el panel de SiteGround, vía C,
# 15-dic-2026) abra un túnel SSH inverso SOLO a 127.0.0.1:9222 de agent-hz498, como akuario, y que
# solo agent (Claude) pueda conectarse a ese puerto. Tres piezas, que poner/quitar ponen y quitan juntas:
#   1. sshd: 99-z4-tunel-chrome.conf, Match User akuario → AllowTcpForwarding remote + PermitListen
#      127.0.0.1:9222. El resto de usuarios sigue sin túneles (AllowTcpForwarding no, en 00-z4.conf).
#   2. ~akuario/.ssh/authorized_keys: la llave de la VM con restrict,port-forwarding,
#      permitlisten="127.0.0.1:9222",command="/usr/bin/false" (sin shell, sin pty, sin nada más).
#   3. ufw (/etc/ufw/before.rules): rechaza las conexiones nuevas a 127.0.0.1:9222 de cualquier usuario
#      que no sea agent (la Zentralita, telegram_agent, incluida). Ojo: las sesiones tg-* van como agent.
#
# Uso, como root (antes, `sudo -v` como orden aparte):
#   sudo bash ~agent/claude-config/agent-hz498/scripts/z4-tunel-chrome.sh poner ['<llave pública de la VM>']
#   sudo bash ~agent/claude-config/agent-hz498/scripts/z4-tunel-chrome.sh estado   # con el túnel abierto,
#                                                         # prueba además agent (sí) y telegram_agent (no)
#   sudo bash ~agent/claude-config/agent-hz498/scripts/z4-tunel-chrome.sh quitar   # deshacer todo
# Sin llave, poner deja la que hubiera. Copias: <fichero>.bck-z4-tunel-<fecha>. Las sesiones SSH abiertas
# no se cortan al recargar sshd ni ufw.
set -euo pipefail

CONF=/etc/ssh/sshd_config.d/99-z4-tunel-chrome.conf
USUARIO=akuario          # quien abre el túnel (desde la VM)
CONSUMIDOR=agent         # el único que puede conectarse al puerto
PUERTO=9222
COMENTARIO=z4-tunel-chrome
OPCIONES="restrict,port-forwarding,permitlisten=\"127.0.0.1:$PUERTO\",command=\"/usr/bin/false\""
UFW=/etc/ufw/before.rules
UFW_ANCLA='-A ufw-before-output -o lo -j ACCEPT'
UFW_INI="# Z4 inicio $COMENTARIO (z4-tunel-chrome.sh): solo $CONSUMIDOR conecta a 127.0.0.1:$PUERTO"
UFW_FIN="# Z4 fin $COMENTARIO"
UFW_REGLA="-A ufw-before-output -o lo -d 127.0.0.1/32 -p tcp -m tcp --syn --dport $PUERTO -m owner ! --uid-owner $CONSUMIDOR -j REJECT --reject-with tcp-reset"
FECHA=$(date +%Y%m%d-%H%M%S)

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
HOME_U=$(getent passwd "$USUARIO" | cut -d: -f6)
AK=$HOME_U/.ssh/authorized_keys

TMPD=$(mktemp -d)
trap 'rm -rf "$TMPD"' EXIT

# --- 1. sshd ---
sshd_poner() {
	cat > "$TMPD/sshd" <<EOF
# Z4 (15-dic-2026): túnel inverso de la VM del Mac de Carlos para su Chrome (panel de SiteGround, vía C).
# Solo $USUARIO y solo 127.0.0.1:$PUERTO. Deshacer: sudo bash ~agent/claude-config/agent-hz498/scripts/z4-tunel-chrome.sh quitar
Match User $USUARIO
	AllowTcpForwarding remote
	PermitListen 127.0.0.1:$PUERTO
# Cierra el bloque: lo que venga después no queda dentro del Match.
Match all
EOF
	install -m 644 -o root -g root "$TMPD/sshd" "$CONF"
	if ! /usr/sbin/sshd -t; then
		rm -f "$CONF"
		echo "ERROR: sshd -t rechaza la configuración; fichero quitado, sshd sin tocar." >&2
		exit 1
	fi
	systemctl reload ssh.service
	echo "sshd: permiso puesto y recargado."
}
sshd_quitar() {
	[ -e "$CONF" ] || { echo "sshd: no había permiso."; return; }
	rm -f "$CONF"
	/usr/sbin/sshd -t && systemctl reload ssh.service
	echo "sshd: permiso quitado y recargado."
}

# --- 2. authorized_keys de akuario ---
llave_valida() {   # $1 = línea pública; deja en LLAVE «tipo base64»
	printf '%s\n' "$1" > "$TMPD/pub"
	ssh-keygen -lf "$TMPD/pub" >/dev/null 2>&1 || { echo "ERROR: no es una llave pública válida." >&2; exit 1; }
	LLAVE=$(awk '{print $1, $2}' "$TMPD/pub")
	case $LLAVE in ssh-ed25519\ *) ;; *) echo "ERROR: se espera una llave ssh-ed25519." >&2; exit 1 ;; esac
}
llave_poner() {
	install -d -m 700 -o "$USUARIO" -g "$USUARIO" "$HOME_U/.ssh"
	if [ -e "$AK" ]; then cp -p "$AK" "$AK.bck-z4-tunel-$FECHA"; fi
	{ grep -v " $COMENTARIO\$" "$AK" 2>/dev/null || true; echo "$OPCIONES $LLAVE $COMENTARIO"; } > "$TMPD/ak"
	install -m 600 -o "$USUARIO" -g "$USUARIO" "$TMPD/ak" "$AK"
	echo "authorized_keys: llave de la VM puesta ($(ssh-keygen -lf "$TMPD/pub" | awk '{print $2}'))."
}
llave_quitar() {
	grep -q " $COMENTARIO\$" "$AK" 2>/dev/null || { echo "authorized_keys: no había llave de la VM."; return; }
	cp -p "$AK" "$AK.bck-z4-tunel-$FECHA"
	grep -v " $COMENTARIO\$" "$AK" > "$TMPD/ak" || true
	install -m 600 -o "$USUARIO" -g "$USUARIO" "$TMPD/ak" "$AK"
	echo "authorized_keys: llave de la VM quitada."
}

# --- 3. ufw ---
ufw_recargar() {   # $1 = copia a la que volver si falla
	if ! ufw reload >/dev/null; then
		cp -p "$1" "$UFW"
		ufw reload >/dev/null || true
		echo "ERROR: ufw reload falló; before.rules restaurado desde $1." >&2
		exit 1
	fi
}
ufw_comprobar() {
	ufw status | grep -q '^Status: active' || { echo "ERROR: ufw no está activo; el bloqueo no serviría. No se ha tocado nada." >&2; exit 1; }
	grep -qF "$UFW_INI" "$UFW" && return 0
	[ "$(grep -cxF -- "$UFW_ANCLA" "$UFW")" = 1 ] \
		|| { echo "ERROR: no encuentro una sola línea «$UFW_ANCLA» en $UFW; no se ha tocado nada." >&2; exit 1; }
}
ufw_poner() {
	grep -qF "$UFW_INI" "$UFW" && { echo "ufw: el bloqueo ya estaba."; return; }
	cp -p "$UFW" "$UFW.bck-z4-tunel-$FECHA"
	awk -v a="$UFW_ANCLA" -v i="$UFW_INI" -v r="$UFW_REGLA" -v f="$UFW_FIN" \
		'$0==a {print i; print r; print f} {print}' "$UFW" > "$TMPD/ufw"
	install -m 640 -o root -g root "$TMPD/ufw" "$UFW"
	ufw_recargar "$UFW.bck-z4-tunel-$FECHA"
	iptables -S ufw-before-output | grep -q -- "--dport $PUERTO" \
		|| { echo "ERROR: la regla no aparece en iptables tras recargar ufw." >&2; exit 1; }
	echo "ufw: bloqueo puesto (solo $CONSUMIDOR conecta a 127.0.0.1:$PUERTO)."
}
ufw_quitar() {
	grep -qF "$UFW_INI" "$UFW" || { echo "ufw: no había bloqueo."; return; }
	cp -p "$UFW" "$UFW.bck-z4-tunel-$FECHA"
	awk -v i="$UFW_INI" -v f="$UFW_FIN" '$0==i {s=1} !s {print} $0==f {s=0}' "$UFW" > "$TMPD/ufw"
	install -m 640 -o root -g root "$TMPD/ufw" "$UFW"
	ufw_recargar "$UFW.bck-z4-tunel-$FECHA"
	echo "ufw: bloqueo quitado."
}

estado() {
	local u
	echo "== sshd (AllowTcpForwarding / PermitListen):"
	for u in "$USUARIO" agent ubuntu; do
		printf '   %-8s ' "$u"
		/usr/sbin/sshd -T -C "user=$u,host=prueba,addr=127.0.0.1" \
			| grep -E '^(allowtcpforwarding|permitlisten) ' | tr '\n' ' '
		echo
	done
	if [ -e "$CONF" ]; then echo "   $CONF existe"; else echo "   $CONF no existe"; fi
	echo "== authorized_keys de $USUARIO: $(grep -c " $COMENTARIO\$" "$AK" 2>/dev/null || true) llave(s) de la VM"
	echo "== ufw: $(ufw status | head -n 1); regla en iptables: $(iptables -S ufw-before-output | grep -c -- "--dport $PUERTO" || true)"
	echo "== Escuchando en 127.0.0.1:$PUERTO:"
	if ss -Hltnpe "sport = :$PUERTO" | grep -q .; then
		ss -Hltnpe "sport = :$PUERTO" | sed 's/^/   /'
		printf '   agent          → '
		runuser -u agent -- curl -fsS -m 5 "http://127.0.0.1:$PUERTO/json/version" 2>&1 \
			| grep -o '"Browser": *"[^"]*"' || echo "NO conecta (mal)"
		printf '   telegram_agent → '
		if runuser -u telegram_agent -- curl -fsS -m 5 -o /dev/null "http://127.0.0.1:$PUERTO/json/version" 2>/dev/null; then
			echo "CONECTA (mal)"
		else
			echo "rechazado (bien)"
		fi
	else
		echo "   nada (túnel cerrado)"
	fi
}

case "${1:-}" in
poner)
	if [ -n "${2:-}" ]; then llave_valida "$2"; fi
	ufw_comprobar
	# Primero el bloqueo, luego la llave y por último el permiso: nunca hay túnel sin bloqueo.
	ufw_poner
	if [ -n "${2:-}" ]; then llave_poner; fi
	sshd_poner
	estado
	;;
quitar)
	sshd_quitar
	llave_quitar
	ufw_quitar
	estado
	;;
estado) estado ;;
*)
	echo "Uso: $0 poner ['<llave pública>'] | quitar | estado" >&2
	exit 2
	;;
esac
