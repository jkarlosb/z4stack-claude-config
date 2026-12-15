#!/bin/bash
# Z4 (15-dic-2026): en el Mac de Carlos (usuario normal, sin sudo), con la VM de UTM encendida.
# Genera la llave del túnel de la VM (ed25519, sin frase: solo sirve para escuchar en 127.0.0.1:9222 de
# agent-hz498) y se la sirve a la VM una sola vez por http://192.168.64.1:8000, junto con z4-vm-chrome.sh.
# No hace falta portapapeles (con una VM de macOS en UTM no es fiable) ni carpetas compartidas.
# Al pulsar Ctrl+C borra todo. Hay que hacerlo ANTES de poner el pf (z4-vm-aislar.sh), que corta a la
# VM el acceso al Mac.
#
# Uso: bash z4-vm-preparar.sh    (desde la carpeta agent-hz498/scripts/mac del clon de claude-config)
# Es para macOS (bash 3.2). Copia en claude-config/agent-hz498/scripts/mac/.
set -euo pipefail

PUERTA=192.168.64.1
PUERTO=8000
AQUI=$(cd "$(dirname "$0")" && pwd)

[ "$(uname -s)" = Darwin ] || { echo "Es para el Mac." >&2; exit 1; }
[ -f "$AQUI/z4-vm-chrome.sh" ] || { echo "Falta z4-vm-chrome.sh junto a este script." >&2; exit 1; }
ifconfig | grep -q "inet $PUERTA " || { echo "No veo $PUERTA en el Mac: enciende la VM y vuelve a lanzarlo." >&2; exit 1; }
command -v python3 >/dev/null || { echo "Falta python3 (Herramientas de línea de comandos de Xcode)." >&2; exit 1; }

D=$(mktemp -d "${TMPDIR:-/tmp}/z4-vm.XXXXXX")
trap 'rm -rf "$D"; echo; echo "Carpeta temporal borrada (la llave ya solo está en la VM)."' EXIT
cp "$AQUI/z4-vm-chrome.sh" "$D/"
ssh-keygen -q -t ed25519 -N '' -C z4-tunel-chrome -f "$D/z4-tunel-chrome"

PUB=$(awk '{print $1, $2}' "$D/z4-tunel-chrome.pub")
ROUTER=$(route -n get default 2>/dev/null | awk '/gateway:/{print $2; exit}')
IPMAC=$(ipconfig getifaddr en0 2>/dev/null || true)

# Lo que ejecuta la VM con una orden corta (hay que teclearla): instala y mide el «antes».
cat > "$D/i" <<FIN
#!/bin/bash
set -euo pipefail
curl -fsSo /tmp/z4-vm-chrome.sh http://$PUERTA:$PUERTO/z4-vm-chrome.sh
bash /tmp/z4-vm-chrome.sh instalar http://$PUERTA:$PUERTO $ROUTER $IPMAC
rm -f /tmp/z4-vm-chrome.sh
echo; echo "Medida del «antes» (sin pf todavía, lo normal es que todo RESPONDA):"
bash "\$HOME/z4/z4-vm-chrome.sh" probar
FIN

cat <<FIN

1) En la VM (Terminal, usuario iachrome), teclea:   curl -fsS $PUERTA:$PUERTO/i|bash
   Instala la llave y dos iconos en el escritorio, y mide el «antes» del aislamiento
   (router ${ROUTER:-?}, Mac ${IPMAC:-?}). Haz una foto o captura del resultado: es el «antes».

2) Cuando la VM termine, vuelve aquí y pulsa Ctrl+C.

3) En agent-hz498 (ssh agent-hz498, sudo -v y luego esta orden), con la llave pública de la VM:
   sudo bash ~agent/claude-config/agent-hz498/scripts/z4-tunel-chrome.sh poner '$PUB'

Sirviendo en http://$PUERTA:$PUERTO (solo se ve desde la VM)…
FIN
cd "$D"
python3 -m http.server --bind "$PUERTA" "$PUERTO"
