#!/bin/bash
# Z4 (15-dic-2026): dentro de la VM de UTM (macOS, usuario estándar iachrome). Abre un Chrome con perfil
# de usar y tirar y --remote-debugging-port=9222, y un túnel SSH inverso a agent-hz498 (como akuario, con
# una llave que solo puede escuchar en 127.0.0.1:9222 de allí) para que Claude lo maneje con Playwright.
# Al cerrar (Ctrl+C o cerrar la ventana) cierra Chrome y borra el perfil: no queda sesión guardada
# (decisión del 15-dic-2026: cada entrada en SiteGround, con un código 2FA de Carlos).
#
# Uso (en la VM, Terminal, usuario iachrome):
#   curl -fsS 192.168.64.1:8000/i|bash    # una vez, con z4-vm-preparar.sh sirviendo en el Mac: llama a
#                                         # «instalar <URL> [IP…]» (llave, iconos) y a «probar»
#   bash ~/z4/z4-vm-chrome.sh abrir       # lo que hace el icono «Chrome para Claude» del escritorio
#   bash ~/z4/z4-vm-chrome.sh probar [IP…] # icono «Probar aislamiento»: Internet sí; el Mac, el router
#                                         # y las IP guardadas al instalar (o las que des), no
# Es para macOS (bash 3.2). Copia en claude-config/agent-hz498/scripts/mac/.
set -euo pipefail

HZ_IP=54.38.78.60
HZ_PUERTO=22498
HZ_USUARIO=akuario
# Llave de host de agent-hz498 (/etc/ssh/ssh_host_ed25519_key.pub, comprobada con ssh-keyscan el 15-dic-2026).
HZ_HOSTKEY='ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIEhZ8rwTZ5S9Vpc8fJsIEoPDgCyuJBXPuAww6tlhYvSx'
CDP=9222
PUERTA=192.168.64.1
DIR=$HOME/z4
LLAVE=$HOME/.ssh/z4-tunel-chrome
CONOCIDOS=$HOME/.ssh/z4-hz498-known_hosts
ICONO="$HOME/Desktop/Chrome para Claude.command"
ICONO_PRUEBA="$HOME/Desktop/Probar aislamiento.command"
IPS=$DIR/probar-ips   # IP del router de casa y del Mac en la red de casa, para «probar»

[ "$(uname -s)" = Darwin ] || { echo "Es para la VM de macOS." >&2; exit 1; }
[ "$(id -u)" -ne 0 ] || { echo "No lo ejecutes como root: va con el usuario estándar (iachrome)." >&2; exit 1; }

chrome() {
	local c
	for c in "/Applications/Google Chrome.app" "$HOME/Applications/Google Chrome.app"; do
		[ -x "$c/Contents/MacOS/Google Chrome" ] && { echo "$c/Contents/MacOS/Google Chrome"; return; }
	done
	echo "No encuentro Google Chrome (ni en /Applications ni en ~/Applications)." >&2
	return 1
}

cdp_vivo() { curl -fsS -m 2 "http://127.0.0.1:$CDP/json/version" >/dev/null 2>&1; }

instalar() {
	local url=${1:?Falta la URL que da z4-vm-preparar.sh en el Mac (http://192.168.64.1:8000)}
	shift
	if id -Gn | tr ' ' '\n' | grep -qx admin; then
		echo "AVISO: este usuario es administrador; la VM está pensada para el usuario estándar iachrome." >&2
	fi
	umask 077
	mkdir -p "$HOME/.ssh" "$DIR"
	chmod 700 "$HOME/.ssh" "$DIR"
	curl -fsS -m 10 "$url/z4-tunel-chrome" -o "$LLAVE.tmp"
	curl -fsS -m 10 "$url/z4-tunel-chrome.pub" -o "$LLAVE.pub.tmp"
	# La privada tiene que corresponder a la pública (si no, el túnel no entraría).
	[ "$(ssh-keygen -yf "$LLAVE.tmp" | awk '{print $2}')" = "$(awk '{print $2}' "$LLAVE.pub.tmp")" ] \
		|| { rm -f "$LLAVE.tmp" "$LLAVE.pub.tmp"; echo "ERROR: la llave bajada no cuadra." >&2; exit 1; }
	mv -f "$LLAVE.tmp" "$LLAVE"
	mv -f "$LLAVE.pub.tmp" "$LLAVE.pub"
	chmod 600 "$LLAVE"
	echo "[$HZ_IP]:$HZ_PUERTO $HZ_HOSTKEY" > "$CONOCIDOS"
	[ "$0" -ef "$DIR/z4-vm-chrome.sh" ] || cp -f "$0" "$DIR/z4-vm-chrome.sh"
	chmod 700 "$DIR/z4-vm-chrome.sh"
	# shellcheck disable=SC2016 # $HOME se expande al abrir el icono, no ahora
	printf '#!/bin/bash\nexec /bin/bash "$HOME/z4/z4-vm-chrome.sh" abrir\n' > "$ICONO"
	chmod 700 "$ICONO"
	[ $# -eq 0 ] || echo "$*" > "$IPS"
	# shellcheck disable=SC2016
	printf '#!/bin/bash\n/bin/bash "$HOME/z4/z4-vm-chrome.sh" probar\nread -rp "Pulsa Enter para cerrar."\n' > "$ICONO_PRUEBA"
	chmod 700 "$ICONO_PRUEBA"
	chrome >/dev/null || echo "Instala Google Chrome en la VM antes de abrirlo." >&2
	echo "Instalado: llave $(ssh-keygen -lf "$LLAVE.pub" | awk '{print $2}'), script en $DIR e icono en el escritorio."
}

# Globales (no local): la trampa de salida corre cuando abrir ya ha terminado.
PERFIL="" CPID="" SPID=""
limpiar() {
	trap - EXIT INT TERM HUP
	[ -n "$SPID" ] && kill "$SPID" 2>/dev/null || true
	[ -n "$CPID" ] && kill "$CPID" 2>/dev/null || true
	wait 2>/dev/null || true
	[ -n "$PERFIL" ] && rm -rf "$PERFIL"
	echo "Chrome cerrado, túnel cerrado y perfil borrado."
}

abrir() {
	local bin n=0
	bin=$(chrome)
	cdp_vivo && { echo "Ya hay algo escuchando en 127.0.0.1:$CDP en la VM; ciérralo antes." >&2; exit 1; }
	[ -s "$LLAVE" ] || { echo "Falta la llave: ejecuta antes «instalar»." >&2; exit 1; }
	trap limpiar EXIT
	trap 'exit 130' INT TERM HUP
	PERFIL=$(mktemp -d "${TMPDIR:-/tmp}/z4-chrome.XXXXXX")
	"$bin" --user-data-dir="$PERFIL" --remote-debugging-port="$CDP" --no-first-run \
		--no-default-browser-check about:blank >/dev/null 2>&1 &
	CPID=$!
	until cdp_vivo; do
		n=$((n + 1))
		[ "$n" -le 30 ] || { echo "Chrome no abre el puerto $CDP." >&2; exit 1; }
		kill -0 "$CPID" 2>/dev/null || { echo "Chrome se ha cerrado al arrancar." >&2; exit 1; }
		sleep 1
	done
	echo "Chrome abierto. Túnel a agent-hz498… (para terminar: cierra Chrome, esta ventana o Ctrl+C)"
	while kill -0 "$CPID" 2>/dev/null; do
		if [ -z "$SPID" ] || ! kill -0 "$SPID" 2>/dev/null; then
			[ -n "$SPID" ] && { echo "$(date +%H:%M:%S) Túnel caído; reintento en 10 s."; sleep 10; }
			ssh -N -p "$HZ_PUERTO" -i "$LLAVE" -o IdentitiesOnly=yes -o BatchMode=yes \
				-o StrictHostKeyChecking=yes -o UserKnownHostsFile="$CONOCIDOS" \
				-o ExitOnForwardFailure=yes -o ServerAliveInterval=15 -o ServerAliveCountMax=3 \
				-R "127.0.0.1:$CDP:127.0.0.1:$CDP" "$HZ_USUARIO@$HZ_IP" &
			SPID=$!
			sleep 3
			kill -0 "$SPID" 2>/dev/null && echo "$(date +%H:%M:%S) Túnel abierto."
		fi
		sleep 2
	done
}

probar() {
	local ip r6
	# Sin IP como argumento, las guardadas al instalar (sin comillas a propósito: es una lista).
	# shellcheck disable=SC2046
	if [ $# -eq 0 ] && [ -s "$IPS" ]; then set -- $(cat "$IPS"); fi
	resultado() { printf '%-42s %s\n' "$1" "$2"; }
	if curl -fsS -m 8 -o /dev/null https://www.google.com; then resultado "Internet (https://www.google.com)" "OK"
	else resultado "Internet (https://www.google.com)" "FALLA (mal)"; fi
	if [ -n "$(dig +short +time=3 +tries=1 @"$PUERTA" www.google.com A 2>/dev/null)" ]; then resultado "DNS del Mac ($PUERTA:53)" "OK"
	else resultado "DNS del Mac ($PUERTA:53)" "FALLA (mal)"; fi
	for ip in "$PUERTA" "$@"; do
		if ping -c 2 -t 4 "$ip" >/dev/null 2>&1; then resultado "ping $ip" "RESPONDE (sin aislar)"
		else resultado "ping $ip" "bloqueado (o no contesta a ping)"; fi
	done
	r6=$(netstat -rn -f inet6 2>/dev/null | awk '$1=="default"{print $2; exit}')
	if [ -n "$r6" ]; then
		if ping6 -c 2 "$r6" >/dev/null 2>&1; then resultado "ping6 al Mac ($r6)" "RESPONDE (sin aislar)"
		else resultado "ping6 al Mac ($r6)" "bloqueado"; fi
	else
		resultado "IPv6" "sin ruta por defecto"
	fi
	echo "Antes de poner el pf, lo normal es «RESPONDE»; después, todo «bloqueado» salvo Internet y DNS."
}

case "${1:-}" in
instalar) shift; instalar "$@" ;;
abrir) abrir ;;
probar) shift; probar "$@" ;;
*) echo "Uso: $0 instalar <URL> [IP…] | abrir | probar [IP…]" >&2; exit 2 ;;
esac
