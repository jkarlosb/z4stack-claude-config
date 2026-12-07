#!/bin/bash
# Z4 (6/7-dic-2026): quita la lectura a «otros» (chmod o-r) a secretos que podía leer cualquier usuario.
# Uso (como root): z4-quita-lectura-otros.sh <lista de rutas, una por línea>
# Guarda el modo anterior en /root/z4-permisos-AAAAMMDD.txt (no se ejecuta dos veces el mismo día).
# Deshacer: while read -r m _ p; do chmod "$m" "$p"; done < /root/z4-permisos-AAAAMMDD.txt
set -euo pipefail
L=${1:?falta la lista}
G=/root/z4-permisos-$(date -u +%Y%m%d).txt
if [ -e "$G" ]; then echo "ya existe $G: no se repite para no pisar la copia"; exit 10; fi
install -m 600 /dev/null "$G"
while IFS= read -r p; do
  [ -n "$p" ] || continue
  if [ ! -f "$p" ]; then echo "no existe: $p"; continue; fi
  stat -c '%a %U:%G %n' "$p" >> "$G"
  chmod o-r "$p"
  stat -c '%a %U:%G %n' "$p"
done < "$L"
echo "copia de los modos: $G ($(wc -l < "$G") ficheros)"
