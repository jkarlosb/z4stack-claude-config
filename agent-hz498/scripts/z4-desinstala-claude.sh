#!/bin/bash
# Z4 (6-dic-2026): desinstala el Claude Code de akuario en este servidor (paso 9 del alta de agent-hz498).
# Uso (como root): z4-desinstala-claude.sh <servidor> parar|retirar
#   parar:   deshabilita claude-rc.service y termina los procesos de Claude de akuario.
#   retirar: mueve ~/.claude, ~/.claude.json, claude-config, .ssh-deploy, traspaso, la unidad y
#            /etc/claude-code a /root/z4-claude-<servidor>-20261206 (solo root; se conserva hasta
#            el 5-ene-2027), borra la sesión de la cuenta (.credentials.json) y quita el binario.
# Deshacer «retirar»: mover de vuelta lo de esa carpeta y reinstalar Claude Code (iniciar sesión otra vez).
set -euo pipefail
SRV=${1:?falta el servidor}
FASE=${2:?falta la fase}
H=/home/akuario
D=/root/z4-claude-$SRV-20261206

procesos() { pgrep -u akuario -a -f '(^|/)claude( |$)|/share/claude/versions/' || true; }

case "$FASE" in
  parar)
    systemctl disable --now claude-rc.service 2>&1 || true
    su -s /bin/bash akuario -c 'tmux -L claude-rc kill-server' 2>/dev/null || true
    sleep 3
    if [ -n "$(procesos)" ]; then pkill -u akuario -f '(^|/)claude( |$)|/share/claude/versions/' || true; sleep 3; fi
    echo "-- procesos de Claude que quedan:"; procesos
    systemctl is-enabled claude-rc.service 2>&1 || true
    ;;
  retirar)
    [ -z "$(procesos)" ] || { echo "Aún hay procesos de Claude; antes, la fase parar"; exit 1; }
    install -d -m 700 "$D"
    UF=$(systemctl show -p FragmentPath --value claude-rc.service 2>/dev/null || true)
    if [ -n "$UF" ] && [ -f "$UF" ]; then mv "$UF" "$D/"; systemctl daemon-reload; fi
    rm -f "$H/.claude/.credentials.json"
    for p in .claude .claude.json claude-config .ssh-deploy traspaso; do
      if [ -e "$H/$p" ]; then mv "$H/$p" "$D/home-akuario-$p"; fi
    done
    UU=$H/.config/systemd/user/claude-rc.service
    if [ -f "$UU" ]; then mv "$UU" "$D/user-claude-rc.service"; fi
    rm -f "$H/.config/systemd/user/default.target.wants/claude-rc.service"
    if [ -d /etc/claude-code ]; then mv /etc/claude-code "$D/etc-claude-code"; fi
    rm -rf "$H/.local/share/claude" "$H/.cache/claude" "$H/.local/state/claude"
    rm -f "$H/.local/bin/claude"
    chown -R root:root "$D"
    chmod -R go-rwx "$D"
    echo "-- $D:"; ls -A "$D"; du -sh "$D"
    if [ -e "$H/.local/bin/claude" ]; then echo "OJO: sigue $H/.local/bin/claude"; else echo "binario de claude retirado"; fi
    ;;
  *) echo "Fase desconocida: $FASE" >&2; exit 2 ;;
esac
