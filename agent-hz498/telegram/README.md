# Bot de Telegram de Z4 (@claudina_agent) en agent-hz498

El equipo (Aida, Nuria y Carlos) encarga tareas a Claude por Telegram. Fuente de la verdad: esta carpeta. Se instala con `sudo ./instalar.sh` (idempotente).

## Piezas
| Pieza | Usuario | Qué hace |
|---|---|---|
| Centralita (`z4-centralita`, tmux `-L tg`, sesión `centralita`) | `telegram_agent` | Claude Code con Channels (plugin oficial `telegram@claude-plugins-official`). Responde dudas y reparte tareas. Sin token, sin certificados y sin SSH. |
| Puerta (`z4-telegram-puerta`) | `tg_puerta` | El servidor del plugin oficial (commit fijo en `/opt/z4-telegram`, de root, con el parche `z4-plugin.patch`), en modo `static`. Tiene el token y la lista de acceso; **solo deja entrar y salir mensajes de los grupos y personas de `access.json`**. |
| Lanzador (`bun-lanzador` → `/usr/local/lib/z4-telegram/bin/bun`) | — | El plugin arranca su servidor con `bun`; el lanzador lo cambia por la puerta vía sudo. La seguridad no depende de él. |
| `z4-tarea` | `agent` | La centralita abre una sesión de agent-hz498 por tarea (`tg-<tarea>`, tmux `claude-rc` y Remote Control; con el Opus más reciente, fijo, y esfuerzo alto: Carlos, 9-dic-2026), le pasa los mensajes nuevos (con su texto literal) o la cierra si lo pide Carlos. Máximo 3 a la vez. |
| `z4-pendientes` | `agent` | La centralita busca en la lista de pendientes de agent-hz498 y apunta al final («Desde Telegram»), sin ver el resto de `~/work` ni poder borrar. Una sola lista. |
| `z4-telegram-enviar` | `tg_puerta` | Una sesión de tarea contesta en el grupo de esa tarea (sale de la cabecera del fichero y tiene que estar en `access.json`). Cada mensaje empieza por «🛠 Claudina · tarea <tema>»: para el grupo hay una sola Claudina, y la centralita sabe de qué tarea se habla cuando alguien responde a ese mensaje (el parche le pasa `reply_to_*`). Si la tarea tiene tema (`thread_id` en la cabecera), escribe en ese tema. |
| `z4-transcribir` | `telegram_agent` | Pasa a texto los audios de voz en local (whisper.cpp de Ubuntu + modelo `small` en `/usr/local/share/z4-whisper`, con suma fija): el audio no sale del servidor. ~1,4 × la duración del audio y ~750 MiB de RAM; una a la vez (medido el 8-dic-2026). |
| Limpieza de adjuntos (`/etc/tmpfiles.d/z4-telegram.conf`) | root | El plugin no borra nunca `/var/lib/z4-telegram/inbox` (audios, fotos, documentos): `systemd-tmpfiles-clean.timer` borra a diario lo de más de 3 días. El original sigue en Telegram. (9-dic-2026) |
| Registro (`z4-tg-registro-mcp`, `z4-tg-accion`, `z4-tg-registro`) | `tg_puerta`, `agent`, `telegram_agent` | Fuente de la verdad en journald, que nadie de ellos puede borrar: la puerta apunta lo que entra y sale de Telegram y los permisos (`z4-tg-puerta`), `z4-telegram-enviar` lo que mandan las tareas (`z4-tg-enviar`) y un hook de la política gestionada (`managed-settings.d/z4-telegram-registro.json`; en hz498 solo valen esos) cada herramienta de la centralita y de las `tg-*` (`z4-tg-acciones`, solo sesiones con `Z4_TAREA`). Ver un día: `sudo z4-tg-registro [AAAA-MM-DD]` (filtra por usuario y da el SHA-256). (9-dic-2026) |
| Bandeja `/srv/z4-bandeja` | grupo `z4bandeja` | Un fichero por tarea; reglas de las sesiones en `~/work/.claude/telegram.md`. |

## Por qué es imposible que hable con otros (no depende de Claude)
- El token está en `/var/lib/z4-telegram/.env` (root:tg_puerta 640) y su copia de origen en `/etc/z4` (root 600). `telegram_agent` no puede leerlos, ni `agent` sin sudo general.
- `access.json` es de root, solo lo lee `tg_puerta`, y el plugin en modo `static` no lo escribe nunca. La carpeta tiene sticky: `tg_puerta` no puede borrar ni sustituir esos ficheros.
- El código de la puerta es de root (`/opt/z4-telegram`), con suma SHA-256 comprobada al instalar.
- La regla de sudo solo permite lanzar la puerta sin argumentos.
- Además, en Telegram: el bot no admite que lo añadan a grupos nuevos (BotFather, `/setjoingroups` → Disable), y en cada grupo solo Carlos puede añadir miembros (permiso «Añadir miembros» quitado a los miembros; el 9-dic-2026 estaba activado tras pasar a supergrupo y se corrigió). Los miembros sí pueden cambiar la información, fijar mensajes y crear temas; por eso Telegram no deja quitar esos permisos al bot como administrador (un administrador no puede tener menos que un miembro).

## Lista de acceso (`access.json`)
- `allowFrom`: solo Carlos (mensajes privados al bot y aprobación de permisos).
- `groups`: un solo grupo (Aida, Nuria, Carlos y el bot); `allowFrom` = los tres. `requireMention: false` (9-dic-2026): le llegan todos los mensajes del grupo y la centralita decide si son para ella (regla en su CLAUDE.md). Sin reacción 👀 (`ackReaction` vacío), para no marcar las charlas entre vosotros.
- **Temas, uno por tarea (9-dic-2026).** El grupo tiene los temas activados; «General» queda para pedir y charlar. La centralita crea el tema al abrir una tarea (`crear_tema`), apunta su `thread_id` en la cabecera de la tarea y lo cierra al terminar (`cerrar_tema`), con ⛔ delante del nombre (los iconos de tema permitidos no tienen ⛔ ni 🚫); también vale un tema creado a mano. Como la API no deja leer el nombre de un tema, la puerta lo guarda en `/var/lib/z4-telegram/z4-temas.json` al crearlo o renombrarlo. Máximo 5 tareas a la vez, y ninguna nueva con menos de 500 MB libres (`z4-tarea`, 9-dic-2026); la centralita lo explica en el grupo y abre la que esperaba cuando hay hueco. El parche pasa `thread_id` y `tema_nombre` en cada mensaje y no trata como respuesta el «responde a» al mensaje que creó el tema. Para eso el bot es **administrador del grupo solo con «Gestionar temas»** (`can_manage_topics`; la Bot API lo exige para `createForumTopic`). Traza en journald: `z4-tema` (`tema_creado`, `tema_cerrado`).
- Cambiarla: editar aquí, commit y `sudo ./instalar.sh`, y reiniciar la centralita.
- **Webs que la centralita abre sin pedir permiso:** `centralita/webs-z4.txt` (Z4 y clientes, con subdominios; `instalar.sh` las añade a su `settings.json`). Las demás piden permiso a Carlos por privado. Sugerencias de mensaje desactivadas (`promptSuggestionEnabled: false`): confundían y nadie escribe ahí. (9-dic-2026)

## Si el bot deja de leer el grupo o hay que volver a meterlo
- **Ajustes que cambian el ID del grupo:** en un grupo normal, activar el historial visible para los nuevos (y otros ajustes de supergrupo) lo convierte en supergrupo con otro ID (`-100…`). Como el bot no puede unirse a grupos, se queda fuera y la puerta no recibe nada, sin dejar rastro. Pasó el 9-dic-2026 a las 17:00 (`-5587167552` → `-1005910514077`). Un supergrupo ya no vuelve a cambiar de ID.
- **Ver el ID real:** `getChatMemberCount` con el ID antiguo devuelve `migrate_to_chat_id`; `getChat` puede dar datos viejos en caché (9-dic-2026). Las consultas, como `tg_puerta` y con el token por `-K` (no en la línea de órdenes).
- **Arreglo:** ID nuevo en `access.json` y en `centralita/CLAUDE.md`, commit, `sudo ./instalar.sh`, reiniciar la centralita y cambiar `chat_id` en la cabecera de las tareas abiertas de `/srv/z4-bandeja`. Volver a meter el bot (Carlos): BotFather `/setjoingroups` → Enable, añadirlo al grupo, `/setjoingroups` → Disable.
- **Avisos (parche `z4-plugin.patch`, 9-dic-2026):** si meten o sacan al bot de cualquier grupo, le cambian el estado (admin, miembro) o un grupo pasa a supergrupo, la puerta avisa a Carlos por privado y lo apunta en journald (`ev: aviso`). Además, la salida de errores del plugin queda en journald (`ev: stderr`). Ver: `sudo z4-tg-registro | grep -E '"ev": "(aviso|stderr)"'`.
- **Avisos de permiso (parche `z4-plugin.patch`, 9-dic-2026):** el privado a Carlos ya no dice solo «Permission: <herramienta>»: lleva, en español, el resumen que escribe la centralita (la `description` de la orden; regla en su CLAUDE.md) y debajo la orden, la URL o el fichero en corto (300 caracteres), para comprobar que el resumen no miente. «Ver más» enseña la entrada completa.
- **Siempre que se vuelva a meter el bot (Carlos, 9-dic-2026), comprobar que nadie lo ha metido en otro grupo:** los avisos `miembro` de ese rato (solo debe salir el grupo del equipo), `getMe` con `can_join_groups: false` y el bot `member` del grupo con `getChatMember`. Telegram no da al bot la lista de sus grupos: lo que asegura que no hable en otro es la puerta (solo los chats de `access.json`).
- **Lo que se dijo mientras estaba fuera no le llega:** pasárselo a la centralita (Carlos o la sesión de agent, por tmux) para que conteste con coherencia.

## Arrancar, parar y ver
- Arrancar: `sudo -u telegram_agent -i /usr/local/bin/z4-centralita`
- Ver: `sudo -u telegram_agent tmux -L tg attach -t centralita` (o Remote Control: «centralita»).
- Parar: `sudo -u telegram_agent tmux -L tg kill-session -t centralita`.
- Tareas abiertas: `sudo -u agent /usr/local/bin/z4-tarea lista`.
- **Grupos de `agent`:** las sesiones `tg-*` heredan los grupos del tmux `claude-rc`, que arranca con el gestor de servicios de usuario de `agent`. Tras añadir `agent` a un grupo (como `z4bandeja`), hay que reiniciarlo: `sudo systemctl restart user@1002` (corta todas las sesiones de `agent`; con linger, `claude-rc` vuelve solo). Comprobar en una sesión nueva con `id`. Hasta entonces, `sg z4bandeja -c '…'`. (9-dic-2026)

## Deshacer todo
`tmux` parado y después, como root: `rm -f /etc/sudoers.d/z4-telegram /etc/tmpfiles.d/z4-telegram.conf /etc/claude-code/managed-settings.d/z4-telegram-registro.json /usr/local/bin/{z4-telegram-puerta,z4-tarea,z4-telegram-enviar,z4-centralita,z4-transcribir,z4-pendientes,z4-tg-accion,z4-tg-registro}; rm -r /usr/local/lib/z4-telegram /opt/z4-telegram /var/lib/z4-telegram /usr/local/share/z4-whisper; apt purge whisper.cpp opus-tools; userdel -r telegram_agent; userdel tg_puerta; groupdel z4bandeja` (la bandeja `/srv/z4-bandeja` y `/etc/z4`, con copia antes).
