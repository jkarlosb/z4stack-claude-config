---
name: z4-recuperar-chat
description: Abrir, recuperar, retomar o desarchivar una conversación (sesión) de Claude Code para usarla por Remote Control desde la web o el móvil, y dudas sobre rewind o Fork en esas sesiones. Úsala siempre antes de recuperar un chat: nunca unarchive_session.
---

# Recuperar conversaciones de Claude Code (archivadas o no) para usarlas por Remote Control
(Sección M del CLAUDE.md global, movida aquí tal cual el 14-dic-2026.)

- Cuando te pida abrir, recuperar o desarchivar una conversación, NO uses unarchive_session (desarchiva, pero queda sin conectar). Usa siempre:
  `tmux -L claude-rc new -d -s <nombre-corto> "cd <carpeta-del-proyecto> && claude --resume <id-local> --rc"`
  (`-L claude-rc` añadido el 15-dic-2026: sin él solo acaba en ese socket si la orden se lanza desde dentro de él.)
- Las sesiones tmux que lanzas tú van al socket `claude-rc`: `tmux -L claude-rc attach -t <nombre>`.
- Rewind (comprobado el 24-nov-2026): en la web y el móvil (Remote Control) no hay rewind en ninguna sesión; la alternativa es Fork desde un mensaje anterior, que solo rebobina la conversación, no los archivos. El rewind de código existe en VS Code y en la terminal (`Esc Esc` o `/rewind`), y no deshace los cambios hechos con Bash.
