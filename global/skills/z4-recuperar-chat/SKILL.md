---
name: z4-recuperar-chat
description: Abrir un chat nuevo por terminal, o recuperar, retomar o desarchivar una conversación (sesión) de Claude Code, para usarla por Remote Control desde la web o el móvil, y dudas sobre rewind o Fork en esas sesiones. Úsala siempre antes de abrir o recuperar un chat: nunca unarchive_session.
---

# Recuperar conversaciones de Claude Code (archivadas o no) para usarlas por Remote Control
(Sección M del CLAUDE.md global, movida aquí tal cual el 14-dic-2026.)

- **Abrir un chat nuevo por terminal: siempre con `~/claude-config/agent-hz498/scripts/z4-abre-chat.sh "<título>" <fichero con el primer mensaje>`**, nunca con `claude --rc` a mano: pone el id en el título y da el enlace. (Carlos, 21-dic-2026: el chat de la migración de IAP salió sin id.)
- Cuando te pida abrir, recuperar o desarchivar una conversación, NO uses unarchive_session (desarchiva, pero queda sin conectar). Usa siempre:
  `tmux -L claude-rc new -d -s <nombre-corto> "cd <carpeta-del-proyecto> && claude --resume <id-local> --rc"`
  (`-L claude-rc` añadido el 15-dic-2026: sin él solo acaba en ese socket si la orden se lanza desde dentro de él.)
- Las sesiones tmux que lanzas tú van al socket `claude-rc`: `tmux -L claude-rc attach -t <nombre>`.
- **Al recuperarla, pásale a Carlos su enlace de claude.ai** (Carlos, 19-dic-2026). Sale de la ficha local del proceso, unos segundos después de arrancar: `p=$(pgrep -f -- "--resume <id-local>" | head -1); jq -r '"https://claude.ai/code/" + .bridgeSessionId' ~/.claude/sessions/$p.json`. Si sale `null` o vacío, espera y repite; si no aparece, `list_sessions` y busca su título.
- **Tareas de Telegram (`tg-*`), pausadas o cerradas: `z4-tarea reanudar <tarea>`, no la orden de tmux** (la `<tarea>` es la de `/srv/z4-bandeja/<tarea>.md`). Quita la marca `.pausa`, retoma la misma conversación con su nombre `tg-<tarea>`, Remote Control y su ventana de compactación (400k desde el 19-dic-2026); la orden genérica deja la marca colgada y la sesión sin esos ajustes. Una `tg-*` «archivada» suele ser la pausa automática (`z4-tareas-pausa.timer`: 2 h sin actividad); `cat /srv/z4-bandeja/<tarea>.pausa` dice cuándo y por qué. (Carlos, 19-dic-2026) **El enlace también aquí:** `reanudar` lo da en su última línea («Enlace: https://claude.ai/code/…»); pásaselo a Carlos tal cual (Carlos, 19-dic-2026; mientras no esté instalado, sácalo con la orden del punto anterior). Antes de `reanudar`, leer el último mensaje de la ficha: la sesión lo recibe como nuevo y lo cumple. Si es una orden de cierre, añadir antes en «Mensajes» que Carlos la reabre y para qué. (21-dic-2026: la del correo de Dinahosting se cerró sola a los 3 minutos y cortó a Carlos.)
- Rewind (comprobado el 24-nov-2026): en la web y el móvil (Remote Control) no hay rewind en ninguna sesión; la alternativa es Fork desde un mensaje anterior, que solo rebobina la conversación, no los archivos. El rewind de código existe en VS Code y en la terminal (`Esc Esc` o `/rewind`), y no deshace los cambios hechos con Bash.
