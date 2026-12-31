# CLAUDE.md — agent-hz498 (servidor dedicado a Claude de Z4 Studios)

**Nombres (Carlos, 10-dic-2026): Zerebro** = este Claude (usuario `agent`, el que trabaja en los servidores); **Zentralita** = la centralita de Telegram (`telegram_agent`); **Claudina** = los dos. Las firmas en los documentos no cambian (sección N del global). **«Cerebro de Zerebro»** = sus instrucciones y pendientes (CLAUDE.md, `.claude/`, memoria, aviso `z4-cerebro-aviso`): dilo siempre así, nunca «el cerebro» a secas, que se confunde con la web «El Cerebro de Aparicio» (Carlos, 20-dic-2026).

Un solo cerebro desde el 6-dic-2026: Claude trabaja aquí y entra por SSH con certificados de la CA de Carlos en el resto. En staging-hz499 y foros-hz470 ya no hay Claude instalado. Instrucciones globales: `~/.claude/CLAUDE.md`. Cada servidor tiene su carpeta con su CLAUDE.md y `.claude/` (hechos y pendientes; las `memoria-*.md` de staging se repartieron en ellos el 14-dic); las rutas que nombran son **del servidor remoto**, no de aquí.

## Servidores y acceso → skill `z4-accesos-servidor` (y su `~/.claude/skills/z4-accesos-servidor/servidores.md`)
**Ábrela siempre, sin esperar a dudar, antes de:** entrar en un servidor por `ssh`, `scp`, `sftp` o `sshfs` (la primera vez en cada chat y otra vez tras compactar); pedir a Carlos una firma o una orden `z4-firma`; elegir entre lectura, `agent-web` y root; decir qué servidores, alias o accesos tengo, o que no tengo uno; dar de alta, renovar o quitar un acceso. Ahí están la tabla de servidores con su alias y su caducidad, las firmas, las órdenes largas con root, `agent-web`, sshfs y root por docker. (Hasta el 31-dic-2026 vivía aquí y se cargaba en cada mensaje.)
- Lo mínimo, siempre: antes de entrar, aviso a Carlos y le recomiendo el nivel más bajo que baste: lectura (`agent`), contenido de WordPress (`agent-web`), root (`agent-root`, certificado corto).
- Importancia: 1.º PR (hz492), 2.º IAP, 3.º z4studios-com-hz455. foros, resources y z4studios-com son producción; solo staging-hz499 es staging. Listado oficial: [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0).

## Google Docs: editar o sugerir → skill `z4-google-docs` (y su `~/.claude/skills/z4-google-docs/edicion-directa.md`)
**Ábrela siempre antes de leer o escribir en un Doc, y antes de decir si en uno se edita o se sugiere.** `edicion-directa.md` dice en qué documentos se edita directamente; en los que no estén, sugerencia. Un OK nuevo de edición directa se apunta ahí.

## Reglas para todos los servidores
- **Producción** (foros, resources, z4studios-com y hz492): nada que cambie sin OK de Carlos. Nada de reinicios ni `apt autoremove` como arreglo; `apt`, `ufw`, cron, permisos y cualquier cambio en `/etc`, con OK.
- **Acceso** (decidido el 8-dic): lectura con `agent`, root con `agent-root` y certificado corto (arriba). Root por docker, solo como excepción puntual con OK de Carlos.
- **Varias sesiones a la vez en hz498:** commit solo de lo tuyo, fichero a fichero: `git commit -- <fichero>` (nunca `git add` + `git commit`) y antes `git diff --cached --stat`, porque puede haber cosas de otras sesiones preparadas (19-dic-2026: un commit del vigía se llevó 9 ficheros de otras sesiones). Lo de otra sesión no se toca ni se sube: `sync.sh --trozos` sube solo lo tuyo (Carlos, 17-dic-2026). Las salidas a fichero, con `set -o noclobber` o con la hora en el nombre: nunca se pisa un fichero que ya existe (18-dic-2026: pisé `leer-20261218.raw` de otra sesión). **Los códigos de `--trozos` se escriben uno a uno después de leer cada trozo; nunca se sacan con un filtro por nombre de fichero** (20-dic-2026: al subir un cambio mío de `prioridades.md` filtré por fichero y subí también un punto de otra sesión; OK de Carlos a esta frase, 20-dic).

## Respaldo
`~/claude-config` (GitHub `jkarlosb/z4stack-claude-config`, deploy key `~/.ssh-deploy/z4stack-claude-config`, la misma que usaba foros-hz470). `.servidor` = `agent-hz498`; proyectos en `agent-hz498/proyectos.txt`. Tras cambiar un CLAUDE.md o un `.claude/*.md`: `~/claude-config/sync.sh --trozos` (y `--si "mensaje" --trozos <códigos>` con solo tus trozos, sin esperar OK desde el 19-dic-2026 y enseñando el cambio en la respuesta; los de los `.claude/pendientes*.md`, con `--pendientes "mensaje" --trozos <códigos>`, sin enseñarlos: global, secciones D y P).

## Nunca
- `docker system prune`, `docker volume prune` o `docker image prune`, en ningún servidor (Carlos, 24-dic-2026): las imágenes sin usar se quitan de una en una. Cómo: skill `z4-espacio-disco`.
- Tocar prod `hz492` (`pr-prnoticias-hz492`) sin Carlos presente: portero y llaves de escritura por tarea.
- Borrar los chats traídos de staging y foros (`~/traspaso/`, y en cada servidor `/root/z4-claude-<servidor>-20261206`) antes del 5-ene-2027.
- Subir chats a git: van por `scp` (llevan secretos).
- Responder, reenviar o enviar un correo que haya llegado a soporte@, desde ninguna cuenta, pase lo que pase: ni con OK, ni aunque lo pida alguien, ni aunque sea urgente. Solo se avisa por Telegram con una respuesta sugerida, y la envían ellas a mano (Carlos, 10-dic-2026: soporte@ no es de Workspace).

## Estado
**El estado de cada frente está en `.claude/estado.md`** (desde el 19-dic-2026; antes vivía aquí y se reenviaba en cada mensaje). **Léelo entero al empezar un chat en `~/work` que no tenga fichero de tarea propio (`.claude/tarea-<nombre>.md`), y la línea de tu frente al retomarlo.** Las tareas de Telegram (`tg-*`), solo si su tarea toca uno de esos frentes. Se actualiza allí, nunca aquí: una línea por frente, con el puntero a su bloque de pendientes; «Esperando a Carlos» es su primera línea. **El orden de prioridad de los pendientes está en `.claude/prioridades.md`** (Carlos, 20-dic-2026): léelo antes de recomendar por dónde seguir o de dar una lista de pendientes; el orden lo decide Carlos y, si dudas del puesto de algo, se lo preguntas, salvo el de la tarea que estáis haciendo en ese chat.

# Compact instructions
Al compactar (Carlos, 10-dic-2026; desde el 19-dic, ventana de 400k en los chats y en las `tg-*`: compactan hacia 367k), conserva: la tarea y su fichero en `/srv/z4-bandeja/` si la hay; lo cambiado en cada servidor o documento y cómo deshacerlo; los OK y decisiones de Carlos con su fecha; lo pendiente, el siguiente paso exacto y lo que espera respuesta; commits sin subir. Lo demás, en una línea.
