#!/usr/bin/env bash
# z4-sg-quita-llave-fija.sh — quita de UNA cuenta de SiteGround la llave fija de Claude (z4-siteground),
# que se salta la firma de Carlos (errores.md, 31-dic-2026). Entra solo con la CA y su certificado.
# Uso: z4-sg-quita-llave-fija.sh <usuario> <c121554|c1102582> mira|quita|repone
#   mira: cuenta las llaves, sin cambiar nada. quita: copia en ~/z4-copias/llave-fija/ y borra esa línea.
#   repone: devuelve la última copia (deshacer).
# Nunca prueba a entrar con la llave quitada: un acceso fallido puede bloquear nuestra IP en SiteGround.
set -euo pipefail
[ $# -eq 3 ] || { echo "uso: $0 <usuario> <c121554|c1102582> mira|quita|repone" >&2; exit 2; }
U=$1; H=$2; ORDEN=$3
[[ "$U" =~ ^u[0-9]+-[a-z0-9]+$ ]] && [[ "$H" =~ ^(c121554|c1102582)$ ]] && [[ "$ORDEN" =~ ^(mira|quita|repone)$ ]] || { echo "ERROR: datos no válidos" >&2; exit 2; }
CERT=${CERT:-$HOME/.ssh/z4-siteground-ca-cert.pub}
hasta=$(ssh-keygen -Lf "$CERT" | sed -n 's/.*Valid: from .* to //p')
[ -n "$hasta" ] && [ "$(date -d "$hasta" +%s)" -gt $(( $(date +%s) + 120 )) ] || { echo "ERROR: certificado caducado o a punto ($hasta); no conecto" >&2; exit 1; }
CLAVE=$(awk '{print $2}' "$HOME/.ssh/z4-siteground.pub")
[[ "$CLAVE" =~ ^AAAA[A-Za-z0-9+/=]{40,}$ ]] || { echo "ERROR: no leo la llave fija" >&2; exit 1; }
sg() { ssh -F /dev/null -p 18765 -i "$HOME/.ssh/z4-siteground-ca" -o CertificateFile="$CERT" -o IdentitiesOnly=yes -o BatchMode=yes -o ConnectTimeout=20 "$U@$H.sgvps.net" "$@"; }
sg bash -s -- "$ORDEN" "$CLAVE" <<'REMOTO'
set -eu
orden=$1; clave=$2; f=$HOME/.ssh/authorized_keys2; c=$HOME/z4-copias/llave-fija
cuenta() { echo "$1: $(grep -c . "$f" || true) líneas, llave fija en $(grep -cF -- "$clave" "$f" || true), CA en $(grep -c cert-authority "$HOME/.ssh/authorized_keys" || true) (authorized_keys)"; }
[ -f "$f" ] || { echo "no hay authorized_keys2"; exit 1; }
cuenta antes
case "$orden" in
  mira) stat -c '%a %y %n' "$f" ;;
  quita)
    [ "$(grep -c cert-authority "$HOME/.ssh/authorized_keys")" -ge 1 ] || { echo "ERROR: sin CA en authorized_keys: nos quedaríamos fuera"; exit 1; }
    [ "$(grep -cF -- "$clave" "$f")" = 1 ] || { echo "ERROR: la llave no está una sola vez"; exit 1; }
    umask 077; mkdir -p "$c"; m=$(date +%Y%m%d-%H%M%S); cp -p "$f" "$c/authorized_keys2.$m"; cmp "$f" "$c/authorized_keys2.$m"
    n=$(grep -c . "$f"); grep -vF -- "$clave" "$c/authorized_keys2.$m" > "$c/nuevo" || true
    [ "$(grep -c . "$c/nuevo" || true)" = $((n - 1)) ] || { echo "ERROR: quitaría más de una línea"; exit 1; }
    cat "$c/nuevo" > "$f"; rm "$c/nuevo"; cuenta después; echo "copia: $c/authorized_keys2.$m" ;;
  repone)
    u=$(find "$c" -name 'authorized_keys2.*' 2>/dev/null | sort | tail -1); [ -n "$u" ] || { echo "ERROR: no hay copia"; exit 1; }
    cat "$u" > "$f"; cuenta después ;;
esac
REMOTO
if [ "$ORDEN" = quita ]; then sg true && echo "Entrada con la CA después del cambio: bien"; fi
