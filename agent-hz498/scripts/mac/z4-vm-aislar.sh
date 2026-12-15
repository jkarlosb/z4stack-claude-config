#!/bin/bash
# Z4 (15-dic-2026): aísla con pf, en el Mac de Carlos, la VM de UTM con el Chrome que maneja Claude
# (panel de SiteGround, vía C). La VM solo sale a Internet: se tiran sus paquetes hacia cualquier red
# privada (la de casa, el propio Mac, Tailscale…), salvo el DNS y el DHCP de la puerta de enlace de UTM,
# y todo su IPv6 (solo tiene ULA; Internet va por IPv4).
# Precedente: la VM de Sngular (jun-2026, anchor com.apple/vm-isolation, temporal); aquí es fijo:
# un LaunchDaemon lo vuelve a cargar al arrancar y cada minuto si falta.
#
# Uso, con la cuenta de administrador del Mac (antes, `sudo -v` como orden aparte):
#   sudo bash z4-vm-aislar.sh poner    # instala reglas, copia del script y LaunchDaemon, y lo carga
#   sudo bash z4-vm-aislar.sh estado   # cómo queda
#   sudo bash z4-vm-aislar.sh quitar   # deshacer (no desactiva pf: puede usarlo macOS)
#   (cargar: lo ejecuta el LaunchDaemon; vuelve a cargar las reglas si faltan y activa pf si está parado)
# Es para macOS (bash 3.2). Copia en claude-config/agent-hz498/scripts/mac/.
set -euo pipefail

RED_VM=192.168.64.0/24     # red «Compartida» de UTM (vmnet), medida en la VM el 15-dic-2026
PUERTA=192.168.64.1        # el Mac visto desde la VM: router y DNS
IF_VM=bridge100            # interfaz del Mac en esa red (la que tiene 192.168.64.1); solo para el IPv6
ANCLA=com.apple/z4-vm-aislar
REGLAS=/etc/pf.anchors/z4-vm-aislar
DIR=/Library/Z4
COPIA=$DIR/z4-vm-aislar.sh
ETIQUETA=com.z4.vm-aislar
PLIST=/Library/LaunchDaemons/$ETIQUETA.plist
REGISTRO=/var/log/z4-vm-aislar.log

[ "$(uname -s)" = Darwin ] || { echo "Es para macOS." >&2; exit 1; }
[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (sudo), con la cuenta de administrador." >&2; exit 1; }

reglas() {
	cat <<EOF
# Z4 (15-dic-2026): generado por z4-vm-aislar.sh; no editar a mano (se cambia en el script).
table <z4_vm_privadas> const { 0.0.0.0/8, 10.0.0.0/8, 100.64.0.0/10, 127.0.0.0/8, 169.254.0.0/16, \\
	172.16.0.0/12, 192.168.0.0/16, 198.18.0.0/15, 224.0.0.0/4, 240.0.0.0/4 }
# DNS y DHCP del Mac (UTM) sí.
pass in quick inet proto { udp, tcp } from $RED_VM to $PUERTA port 53
pass in quick inet proto udp from $RED_VM port 68 to { $PUERTA, 255.255.255.255 } port 67
# Nada más hacia redes privadas, multicast ni el propio Mac.
block drop in quick inet from $RED_VM to <z4_vm_privadas>
# IPv6 de la VM, nada (sin IPv6 global; así no llega al Mac por fe80:: ni fd..::).
block drop in quick on $IF_VM inet6 all
EOF
}

registro() { echo "$(date '+%Y-%m-%d %H:%M:%S') $*" >> "$REGISTRO"; }

cargar() {
	if ! pfctl -a "$ANCLA" -sr 2>/dev/null | grep -q 'z4_vm_privadas'; then
		pfctl -a "$ANCLA" -f "$REGLAS" 2>/dev/null
		registro "reglas cargadas en $ANCLA"
	fi
	if ! pfctl -s info 2>/dev/null | grep -q '^Status: Enabled'; then
		pfctl -E >/dev/null 2>&1
		registro "pf activado"
	fi
}

plist() {
	cat <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
	<key>Label</key><string>$ETIQUETA</string>
	<key>ProgramArguments</key>
	<array><string>/bin/bash</string><string>$COPIA</string><string>cargar</string></array>
	<key>RunAtLoad</key><true/>
	<key>StartInterval</key><integer>60</integer>
	<key>StandardErrorPath</key><string>$REGISTRO</string>
</dict>
</plist>
EOF
}

interfaz_real() { ifconfig 2>/dev/null | awk -v ip="$PUERTA" '/^[a-z]/{i=$1; sub(":$","",i)} $1=="inet" && $2==ip {print i}'; }

estado() {
	echo "== pf: $(pfctl -s info 2>/dev/null | awk '/^Status:/{print $2; exit}')"
	echo "== Reglas en $ANCLA:"
	pfctl -a "$ANCLA" -sr 2>/dev/null || true
	echo "== Tabla z4_vm_privadas:"
	pfctl -a "$ANCLA" -t z4_vm_privadas -T show 2>/dev/null | tr -s ' ' | tr '\n' ' '; echo
	echo "== LaunchDaemon $ETIQUETA:"
	launchctl print "system/$ETIQUETA" 2>/dev/null | awk '/^\tstate|last exit code/' || echo "   no cargado"
	local i; i=$(interfaz_real)
	if [ -z "$i" ]; then
		echo "== Interfaz de la VM: no la veo (¿VM apagada?). Las reglas IPv4 valen igual; la de IPv6 espera a $IF_VM."
	elif [ "$i" = "$IF_VM" ]; then
		echo "== Interfaz de la VM: $i (bien)"
	else
		echo "== AVISO: la VM está en $i, no en $IF_VM: la regla de IPv6 no se aplica. Cambia IF_VM y vuelve a poner." >&2
	fi
	[ -s "$REGISTRO" ] && { echo "== Últimas líneas de $REGISTRO:"; tail -n 5 "$REGISTRO"; } || true
}

case "${1:-}" in
poner)
	TMP=$(mktemp)
	trap 'rm -f "$TMP"' EXIT
	reglas > "$TMP"
	pfctl -a "$ANCLA" -nf "$TMP" || { echo "ERROR: pfctl rechaza las reglas; no se ha tocado nada." >&2; exit 1; }
	install -d -m 755 -o root -g wheel "$DIR"
	install -m 755 -o root -g wheel "$0" "$COPIA"
	install -m 644 -o root -g wheel "$TMP" "$REGLAS"
	plist > "$TMP"
	plutil -lint "$TMP" >/dev/null
	install -m 644 -o root -g wheel "$TMP" "$PLIST"
	launchctl bootout "system/$ETIQUETA" 2>/dev/null || true
	pfctl -a "$ANCLA" -f "$REGLAS" 2>/dev/null   # las de ahora, aunque hubiera otras cargadas
	registro "poner: reglas instaladas"
	launchctl bootstrap system "$PLIST"
	cargar
	estado
	;;
quitar)
	launchctl bootout "system/$ETIQUETA" 2>/dev/null || true
	rm -f "$PLIST"
	pfctl -a "$ANCLA" -F all 2>/dev/null || true
	rm -f "$REGLAS" "$COPIA"
	rmdir "$DIR" 2>/dev/null || true
	registro "quitar: reglas y LaunchDaemon quitados"
	estado
	;;
estado) estado ;;
cargar) cargar ;;
*) echo "Uso: $0 poner|quitar|estado" >&2; exit 2 ;;
esac
