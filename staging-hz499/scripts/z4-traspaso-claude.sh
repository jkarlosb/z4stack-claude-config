#!/bin/bash
# Z4 (6-dic-2026): empaqueta lo de Claude de staging-hz499 (instrucciones, memoria, chats y
# claude-config) para que agent-hz498 lo copie por scp. Nunca la credencial de la cuenta.
# Lo ejecuta agent con sudo, sin argumentos. Se borra en el paso 9 (desinstalar el Claude de staging).
set -euo pipefail
umask 077
DEST=/home/agent/traspaso
FICHERO="$DEST/claude-staging-hz499-$(date -u +%Y%m%dT%H%M%SZ).tar.gz"
install -d -m 700 -o agent -g agent "$DEST"
rm -f "$DEST"/claude-staging-hz499-*.tar.gz
tar -czf "$FICHERO" --exclude='.credentials.json' --ignore-failed-read \
  -C / home/akuario/.claude/CLAUDE.md home/akuario/.claude/settings.json \
  home/akuario/.claude/projects home/akuario/.claude/plans home/akuario/.claude/history.jsonl \
  home/akuario/.claude/uploads home/akuario/.claude/file-history \
  home/akuario/claude-config z4/CLAUDE.md z4/.claude z4/claude
chown agent:agent "$FICHERO"
sha256sum "$FICHERO" | tee "$FICHERO.sha256"
chown agent:agent "$FICHERO.sha256"
