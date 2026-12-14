#!/bin/bash
# Z4 (14-dic-2026): lista las llaves SSH autorizadas de un servidor (huella, tipo, comentario, fichero,
# dueño y fechas) y marca con ★ las huellas buscadas. Solo lee; no cambia nada.
# Se ejecuta desde agent-hz498, sin copiarlo al servidor:
#   root:              ssh <srv>-root 'sudo -n bash -s -- [--privadas] [SHA256:… …]' < z4-huellas-llaves.sh
#   sin root (hosting): ssh <alias> 'bash -s -- [--privadas] [SHA256:… …]' < z4-huellas-llaves.sh
# Con root recorre todos los sistemas de ficheros locales; sin root, solo $HOME (no barre un hosting compartido).
# --privadas: busca además ficheros de llave privada y da solo su huella (nunca el contenido). Lee secretos:
#   en Z4 necesita el OK de Carlos (regla de inyección, disparador 3). Antes de leer cada una enseña su stat
#   (fecha de último acceso), porque leerla puede cambiarla.
# Salida: líneas separadas por tabuladores, con cabecera. Sale 0 aunque no encuentre nada.
set -u
PRIV=0; BUSCA=()
for a in "$@"; do
  case $a in
    --privadas) PRIV=1 ;;
    SHA256:*) BUSCA+=("$a") ;;
    *) echo "argumento desconocido: $a" >&2; exit 2 ;;
  esac
done

marca() { local h; for h in "${BUSCA[@]+"${BUSCA[@]}"}"; do [ "$1" = "$h" ] && { echo "★"; return; }; done; echo "-"; }
TIPOS='^(ssh-(rsa|dss|ed25519)|ecdsa-sha2-nistp(256|384|521)|sk-(ssh-ed25519|ecdsa-sha2-nistp256)@openssh\.com)$'

# Ficheros que mirar
if [ "$(id -u)" -eq 0 ]; then
  RAICES=$(findmnt -rno TARGET -t ext2,ext3,ext4,xfs,btrfs,zfs | sort -u)
  MODO=root
else
  RAICES="$HOME/"   # barra final: en SiteGround el home es un enlace simbólico y find -xdev no lo sigue (14-dic-2026)
  MODO="usuario $(id -un)"
fi
echo "# $(hostname) | $(date '+%F %T %Z') | modo: $MODO | buscadas: ${#BUSCA[@]}"

LISTA=$(for r in $RAICES; do
  nice -n 19 find "$r" -xdev -type f \( -name 'authorized_keys*' -o -name '*.pub' \) -size -200k 2>/dev/null
done | grep -v -E '/(proc|sys)/' | sort -u)
# CA de confianza de sshd (si hay root y sshd)
if [ "$MODO" = root ] && command -v sshd >/dev/null; then
  CA=$(sshd -T 2>/dev/null | awk '$1=="trustedusercakeys"{print $2}')
  [ -n "$CA" ] && [ "$CA" != none ] && LISTA=$(printf '%s\n%s\n' "$LISTA" "$CA" | sort -u)
fi

printf 'marca\thuella\tbits\ttipo\tcomentario\topciones\tfichero\tdueño\tmodificado\n'
while IFS= read -r f; do
  [ -n "$f" ] && [ -r "$f" ] || continue
  duen=$(stat -c %U "$f"); mod=$(stat -c %y "$f" | cut -d. -f1)
  while IFS= read -r l || [ -n "$l" ]; do
    case $l in ''|'#'*) continue ;; esac
    # Separa opciones (from=, command=…) de «tipo base64 comentario»
    read -r -a t <<<"$l"
    i=0; while [ $i -lt ${#t[@]} ] && ! [[ ${t[$i]} =~ $TIPOS ]]; do i=$((i+1)); done
    [ $i -lt ${#t[@]} ] || continue
    tipo=${t[$i]}; b64=${t[$((i+1))]:-}; com="${t[*]:$((i+2))}"
    opc=$([ $i -gt 0 ] && echo sí || echo no)
    r=$(printf '%s %s\n' "$tipo" "$b64" | ssh-keygen -lf - 2>/dev/null) || continue
    bits=${r%% *}; h=$(awk '{print $2}' <<<"$r")
    printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$(marca "$h")" "$h" "$bits" "$tipo" "${com:--}" "$opc" "$f" "$duen" "$mod"
  done <"$f"
done <<<"$LISTA"

[ $PRIV -eq 1 ] || exit 0
echo
echo "# Llaves privadas (solo huella; atime anotado antes de leer)"
printf 'marca\thuella\tbits\ttipo\tfichero\tdueño\tpermisos\tmodificado\túltimo_acceso\n'
if [ "$MODO" = root ]; then DIRS=$(ls -d /root /home /z4 /srv /opt /var/www /var/lib/docker/volumes /etc/ssh 2>/dev/null); else DIRS="$HOME/"; fi
for d in $DIRS; do
  nice -n 19 find "$d" -xdev -type f -size -20k ! -name '*.pub' ! -name 'ssh_host_*' \
    \( -path '*/.ssh/*' -o -name 'id_*' -o -name '*.pem' -o -name '*.key' \) 2>/dev/null
done | sort -u | while IFS= read -r f; do
  # stat antes de leer nada del fichero
  s=$(stat -c "%U"$'\t'"%a"$'\t'"%y"$'\t'"%x" "$f" | sed -E 's/\.[0-9]+ [+-][0-9]{4}//g')
  # Cabecera leída sin tocar la fecha de acceso (O_NOATIME: root o dueño del fichero)
  dd if="$f" bs=64 count=1 iflag=noatime status=none 2>/dev/null | grep -q -- '-----BEGIN .*PRIVATE KEY-----' || continue
  if r=$(ssh-keygen -lf "$f" 2>/dev/null </dev/null); then
    bits=${r%% *}; h=$(awk '{print $2}' <<<"$r"); tipo=$(sed -E 's/.*\(([^)]*)\)$/\1/' <<<"$r")
  else
    bits=-; h="(cifrada o ilegible)"; tipo=-
  fi
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$(marca "$h")" "$h" "$bits" "$tipo" "$f" "$s"
done
