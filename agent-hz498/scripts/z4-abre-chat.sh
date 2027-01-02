#!/bin/bash
# z4-abre-chat.sh — abre un chat nuevo de Claude en ~/work para usarlo desde la app (Remote Control), con el
# título y el id puestos desde el principio: «<título> · <8 primeros del id local>» (Carlos, 21-dic-2026).
# En los chats de terminal no existe set_session_title: si no se pone al abrir, el id se queda sin poner.
# Uso: z4-abre-chat.sh "<título>" <fichero con el primer mensaje> [opciones de claude, p. ej. --model haiku]
# Modelo y esfuerzo si no se dicen: Opus y alto, lo habitual hoy (Carlos, 21-dic-2026: no es una regla fija; se
# cambia aquí cuando cambie, o en cada llamada). Sin decirlo, Claude Code abre con esfuerzo medio.
# Para retomar uno que ya existe: skill z4-recuperar-chat. Tareas de Telegram: z4-tarea.
# Deshacer: tmux -L claude-rc kill-session -t chat-<8 primeros del id>
set -euo pipefail
titulo=${1:-}; fich=${2:-}
if [ -z "$titulo" ] || [ ! -s "$fich" ]; then echo 'Uso: z4-abre-chat.sh "<título>" <fichero con el primer mensaje> [opciones de claude]' >&2; exit 1; fi
shift 2
case " $* " in *" --model"*) ;; *) set -- "$@" --model opus ;; esac
case " $* " in *" --effort"*) ;; *) set -- "$@" --effort high ;; esac
# tmux abre la ventana con el PATH de quien llama; el de un chat de la app no lleva ~/.local/bin y «claude» no se
# encontraba: la ventana se cerraba sin decir nada (2-ene-2027).
export PATH="$HOME/.local/bin:/usr/local/bin:/usr/bin:/bin"
command -v claude >/dev/null || { echo "No encuentro claude en $PATH" >&2; exit 1; }
id=$(cat /proc/sys/kernel/random/uuid); corto=${id:0:8}
nombre="$titulo · $corto"
orden=$(printf '%q ' claude --session-id "$id" --name "$nombre" --remote-control "$nombre" "$@" "$(cat "$fich")")
tmux -L claude-rc new-session -d -s "chat-$corto" -c "$HOME/work" "$orden"
echo "Título: $nombre"; echo "Id local: $id"
for _ in $(seq 30); do
  for f in "$HOME"/.claude/sessions/*.json; do
    b=$(jq -r --arg i "$id" 'select(.sessionId==$i) | .bridgeSessionId // empty' "$f" 2>/dev/null || true)
    if [ -n "$b" ]; then echo "Enlace: https://claude.ai/code/$b"; exit 0; fi
  done
  sleep 1
done
echo "Sin enlace en 30 s: mira «tmux -L claude-rc attach -t chat-$corto»." >&2; exit 1
