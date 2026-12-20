#!/bin/bash
# z4-instala-hooks-gasto.sh — instala en agent-hz498 la red de seguridad del gasto en subagentes (Carlos, 20-dic-2026):
#   z4-agente-modelo   (nuevo)       PreToolUse «Agent|Task»: rechaza lanzar un subagente sin modelo explícito, para que
#                                    Claude lo piense en el momento; con modelo, sea cual sea, pasa. No toca a Zentralita.
#   z4-aviso-contexto  (actualizado) UserPromptSubmit: además, avisa del coste de la sesión al cruzar 20 $, 50 $ y luego
#                                    cada 50 $ (a precio de API, hilo y subagentes). No toca a Zentralita.
# Regla a la que sirven: CLAUDE.md global, D, «Subagentes y modelo: con cabeza y avisando si es caro».
# Van en la política gestionada porque /etc/claude-code/managed-settings.json tiene allowManagedHooksOnly.
# Uso, como root (regla «congelar antes de revisar», CLAUDE.md global, H): se ejecuta la copia de root, nunca la de
# ~agent, que puede cambiar Claude. El script se niega a ejecutarse desde fuera de /usr/local/sbin/z4/.
#   1) sudo -v
#   2) Copia congelada (una carpeta por instalación):
#        sudo install -d -m 755 -o root -g root /usr/local/sbin/z4/hooks-gasto-<fecha>
#        sudo install -m 644 -o root -g root ~agent/claude-config/agent-hz498/scripts/{z4-instala-hooks-gasto.sh,z4-aviso-contexto.py,z4-agente-modelo.py} /usr/local/sbin/z4/hooks-gasto-<fecha>/
#   3) sudo bash /usr/local/sbin/z4/hooks-gasto-<fecha>/z4-instala-hooks-gasto.sh
#      Enseña las sumas sha256 (para cotejar con las que da Claude), el diff con lo instalado y pregunta antes de instalar.
# Deshacer (lo dice también al terminar):
#   sudo install -m 755 -o root -g root /usr/local/sbin/z4/hooks-gasto-<fecha>/z4-aviso-contexto.anterior /usr/local/bin/z4-aviso-contexto
#   sudo rm -f /usr/local/bin/z4-agente-modelo /etc/claude-code/managed-settings.d/z4-agente-modelo.json
set -euo pipefail

[ "$(id -u)" -eq 0 ] || { echo "Hay que ejecutarlo como root (con sudo)." >&2; exit 1; }
AQUI="$(cd "$(dirname "$0")" && pwd -P)"
case "$AQUI" in
  /usr/local/sbin/z4/*) ;;
  *) echo "Se ejecuta la copia congelada de /usr/local/sbin/z4/, no esta ($AQUI). Mira la cabecera." >&2; exit 1 ;;
esac
BIN=/usr/local/bin
POL=/etc/claude-code/managed-settings.d

for f in z4-instala-hooks-gasto.sh z4-aviso-contexto.py z4-agente-modelo.py; do
  [ -f "$AQUI/$f" ] && [ ! -L "$AQUI/$f" ] || { echo "Falta $AQUI/$f" >&2; exit 1; }
  [ "$(stat -c '%u %a' "$AQUI/$f")" = "0 644" ] || { echo "$AQUI/$f tiene que ser de root y 644" >&2; exit 1; }
done
# Comprueba la sintaxis sin dejar __pycache__ en ningún sitio.
for f in z4-aviso-contexto.py z4-agente-modelo.py; do
  /usr/bin/python3 -I -c 'import sys; compile(open(sys.argv[1]).read(), sys.argv[1], "exec")' "$AQUI/$f"
done

echo "== Sumas de la copia congelada (cotéjalas con las que te ha dado Claude):"
( cd "$AQUI" && sha256sum z4-instala-hooks-gasto.sh z4-aviso-contexto.py z4-agente-modelo.py )
echo
echo "== z4-aviso-contexto: diff entre lo instalado y lo nuevo"
if [ -f "$BIN/z4-aviso-contexto" ]; then
  diff -u "$BIN/z4-aviso-contexto" "$AQUI/z4-aviso-contexto.py" || true
else
  echo "(no hay ninguno instalado)"
fi
echo
echo "== z4-agente-modelo: $(if [ -f "$BIN/z4-agente-modelo" ]; then echo "diff entre lo instalado y lo nuevo"; else echo "nuevo, $(wc -l < "$AQUI/z4-agente-modelo.py") líneas (para leerlo: less $AQUI/z4-agente-modelo.py)"; fi)"
if [ -f "$BIN/z4-agente-modelo" ]; then diff -u "$BIN/z4-agente-modelo" "$AQUI/z4-agente-modelo.py" || true; fi
echo
read -r -p "¿Instalar los dos hooks? (s/N) " r
[ "$r" = s ] || { echo "No se ha instalado nada."; exit 1; }

# Copia de lo que había, para la vuelta atrás (no pisa una copia anterior).
if [ -f "$BIN/z4-aviso-contexto" ] && [ ! -e "$AQUI/z4-aviso-contexto.anterior" ]; then
  cp -a "$BIN/z4-aviso-contexto" "$AQUI/z4-aviso-contexto.anterior"
fi
install -m 755 -o root -g root "$AQUI/z4-aviso-contexto.py" "$BIN/z4-aviso-contexto"
install -m 755 -o root -g root "$AQUI/z4-agente-modelo.py" "$BIN/z4-agente-modelo"
install -d -m 755 -o root -g root "$POL"

TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
cat > "$TMP/z4-agente-modelo.json" <<JSON
{
  "hooks": {
    "PreToolUse": [{"matcher": "Agent|Task", "hooks": [{"type": "command", "command": "/usr/bin/python3 -I $BIN/z4-agente-modelo", "timeout": 5}]}]
  }
}
JSON
/usr/bin/python3 -I -c 'import json, sys; json.load(open(sys.argv[1]))' "$TMP/z4-agente-modelo.json"
install -m 644 -o root -g root "$TMP/z4-agente-modelo.json" "$POL/z4-agente-modelo.json"
# z4-aviso-contexto.json no cambia (misma orden): no se toca.

# Prueba mínima de lo instalado: con una entrada rota, los dos salen con 0 y sin decir nada.
for b in z4-aviso-contexto z4-agente-modelo; do
  s=$(echo 'rota' | /usr/bin/python3 -I "$BIN/$b") && [ -z "$s" ] || { echo "AVISO: $b no pasa la prueba mínima" >&2; exit 1; }
done

ls -l "$BIN/z4-aviso-contexto" "$BIN/z4-agente-modelo" "$POL/z4-agente-modelo.json"
echo "Instalado. Dile a Claude que lo compruebe (él lanza un agente sin modelo, que debe rechazarse, y uno con Haiku)."
echo "Deshacer:"
[ -e "$AQUI/z4-aviso-contexto.anterior" ] && echo "  sudo install -m 755 -o root -g root $AQUI/z4-aviso-contexto.anterior $BIN/z4-aviso-contexto"
echo "  sudo rm -f $BIN/z4-agente-modelo $POL/z4-agente-modelo.json"
