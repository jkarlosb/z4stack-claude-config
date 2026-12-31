#!/bin/bash
# Z4 (15-dic-2026): logs para la lectura de Claude (usuario agent, sin sudo ni docker), decisión
# de Carlos del 15-dic-2026 (opción a+b). Dos piezas:
#   a) z4-logs <contenedor> [--since 2h|30m|AAAA-MM-DD[THH:MM[:SS]]] [--tail N]
#      = docker logs --timestamps de una lista cerrada de contenedores, con sudo solo para esa
#      orden. Nunca docker exec ni docker inspect (el entorno de los contenedores lleva contraseñas).
#   b) ACL de solo lectura de agent en /z4/web/logs (y por defecto en sus carpetas, para lo que
#      cree logrotate después). Sin sudo, pero no cubre docker logs.
# Antes de dar la ACL, busca en /z4/web/logs ficheros que nombren contraseñas (como el backups.log
# de antes del commit 9baadf4) y, si hay, se para sin tocar nada: solo muestra nombre y recuento.
# Uso (como root): z4-alta-logs.sh <contenedor> [<contenedor>...]
#   En una web de z4stack, los seis: server web db certs cron backups (Carlos, 31-dic-2026: backups también,
#   en todas las webs de z4stack; la lista del 15-dic no lo llevaba). La lista va escrita en la petición de firma.
# Deshacer entero (lo que añade el paso 3 sale en la salida, «paso de agent añadido en …»):
#   rm /usr/local/sbin/z4-logs /etc/sudoers.d/z4-agent-logs
#   setfacl -R -x u:agent /z4/web/logs; find /z4/web/logs -type d -exec setfacl -d -x u:agent {} +
#   y, si el paso 3 lo añadió: setfacl -x u:agent /z4 (o /z4/web)
set -euo pipefail
U=agent
L=/z4/web/logs
ZL=/usr/local/sbin/z4-logs
S=/etc/sudoers.d/z4-agent-logs
[ $# -ge 1 ] || { echo "uso: $0 <contenedor> [<contenedor>...]"; exit 2; }

getent passwd "$U" >/dev/null || { echo "no existe el usuario $U"; exit 10; }
if [ -e "$ZL" ] || [ -e "$S" ]; then echo "ya existe $ZL o $S"; exit 11; fi
[ -d "$L" ] || { echo "no existe $L"; exit 12; }
command -v setfacl >/dev/null || { echo "falta setfacl (paquete acl)"; exit 13; }
for c in "$@"; do
  case $c in *[!a-zA-Z0-9_.-]*|'') echo "nombre de contenedor raro: $c"; exit 14 ;; esac
  docker container inspect -f '{{.Name}}' "$c" >/dev/null || { echo "no existe el contenedor $c"; exit 15; }
done

# 0) Secretos en los logs: solo nombre del fichero y número de líneas, nunca el contenido
# (21-dic-2026, OK de Carlos: solo contraseñas en órdenes; el filtro anterior saltaba con cualquier
# URL con «-p…» o «password=» de los logs de nginx. No avisa de una contraseña dentro de una URL.)
# 31-dic-2026: no cuenta «-p***», que es la contraseña ya tapada por do-backup.sh.
PAT='MYSQL_PWD|--password[= ][^ *]|mysql(dump|admin)?[^|]* -p[^ *]'
SOSP=$(grep -rIlE -e "$PAT" "$L" 2>/dev/null || true)
if [ -n "$SOSP" ]; then
  echo "Ficheros de $L que pueden llevar contraseñas (revisar antes de dar la ACL):"
  while read -r f; do
    printf '  %s: %s líneas\n' "$f" "$(grep -IcE -e "$PAT" "$f")"
  done <<< "$SOSP"
  exit 16
fi

# 1) z4-logs, propiedad de root; la lista de contenedores va fija dentro
cat > "$ZL" <<EOF
#!/bin/bash
# Z4 (15-dic-2026): docker logs de solo lectura para Claude (lo instala z4-alta-logs.sh).
set -euo pipefail
PERMITIDOS="$*"
EOF
cat >> "$ZL" <<'EOF'
uso() { echo "uso: z4-logs <contenedor> [--since 2h|30m|AAAA-MM-DD[THH:MM[:SS]]] [--tail N<=5000]; contenedores: $PERMITIDOS" >&2; exit 2; }
[ $# -ge 1 ] || uso
c=$1; shift
case " $PERMITIDOS " in *" $c "*) ;; *) uso ;; esac
since=""; tail=500
while [ $# -gt 0 ]; do
  case $1 in
    --since) [ $# -ge 2 ] || uso; since=$2; shift 2
      [[ $since =~ ^[0-9]{1,4}[smh]$ || $since =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}(T[0-9]{2}:[0-9]{2}(:[0-9]{2})?)?$ ]] || uso ;;
    --tail) [ $# -ge 2 ] || uso; tail=$2; shift 2
      [[ $tail =~ ^[0-9]{1,4}$ ]] && [ "$tail" -ge 1 ] && [ "$tail" -le 5000 ] || uso ;;
    *) uso ;;
  esac
done
a=(--timestamps --tail "$tail")
[ -n "$since" ] && a+=(--since "$since")
logger -t z4-logs "(${SUDO_USER:-?}) $c ${a[*]}"
exec /usr/bin/docker logs "${a[@]}" "$c"
EOF
chown root:root "$ZL"; chmod 755 "$ZL"
bash -n "$ZL"

# 2) sudo solo para z4-logs (validado antes de instalarlo)
T=$(mktemp)
printf '# Z4 (15-dic-2026): logs para la lectura de Claude (z4-alta-logs.sh)\n%s ALL=(root) NOPASSWD: %s\n' "$U" "$ZL" > "$T"
visudo -cf "$T" >/dev/null
install -o root -g root -m 440 "$T" "$S"; rm -f "$T"
visudo -c >/dev/null

# 3) ACL: paso hasta /z4/web/logs (solo si falta) y lectura dentro, también por defecto
for d in /z4 /z4/web; do
  if ! sudo -u "$U" test -x "$d"; then
    setfacl -m "u:$U:x" "$d"; echo "paso de $U añadido en $d"
  fi
done
setfacl -R -m "u:$U:rX" "$L"
find "$L" -type d -exec setfacl -d -m "u:$U:rX" {} +

# 4) Comprobaciones como agent
sudo -l -U "$U" | tail -1
sudo -u "$U" ls "$L" >/dev/null && echo "agent lee $L"
sudo -u "$U" sudo -n "$ZL" "$1" --tail 1 >/dev/null && echo "agent usa z4-logs ($1)"
if sudo -u "$U" sudo -n "$ZL" "$1" --tail 1 --since 'x;id' >/dev/null 2>&1; then echo "ERROR: z4-logs acepta argumentos raros"; exit 17; fi
stat -c '%a %U:%G %n' "$ZL" "$S"
echo "OK logs para $U: contenedores $*"
