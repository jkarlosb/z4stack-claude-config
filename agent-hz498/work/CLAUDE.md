# CLAUDE.md — agent-hz498 (servidor dedicado a Claude de Z4 Studios)

Un solo cerebro desde el 6-dic-2026: Claude trabaja aquí y entra por SSH con certificados de la CA de Carlos en el resto. En staging-hz499 y foros-hz470 ya no hay Claude instalado. Instrucciones globales: `~/.claude/CLAUDE.md`. Cada servidor tiene su carpeta con su CLAUDE.md y `.claude/` (hechos, pendientes y la memoria de antes en `memoria-*.md`); las rutas que nombran son **del servidor remoto**, no de aquí.

## Servidores y acceso (`~/.ssh/config`)
Listado oficial de todos los servidores de Z4: [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0) (edición directa). Aquí, solo los que usa Claude. **Importancia (Carlos, 7-dic-2026): 1.º PR (hz492), 2.º IAP (`iap-internationalacademicprograms-hz503`, Dinahosting; sin acceso de Claude), 3.º z4studios-com-hz455.** foros, resources y z4studios-com son producción; solo staging-hz499 es staging.

| Servidor | Carpeta | Lectura (agent, sin sudo ni docker) | Administración (akuario) |
|---|---|---|---|
| `staging-hz499` | `staging-hz499/` | `staging-hz499`; sftp como `www-data` para sshfs | `staging-hz499-admin`: sudo con contraseña; root por docker, como foros |
| `foros-hz470` | `foros-hz470/` | `foros-hz470` | `foros-hz470-admin`: root solo por docker, siempre `--pull=never` |
| `resources-hz458` | `resources-hz458/` | `resources-hz458` | `resources-hz458-admin`, igual que foros |
| `z4studios-com-hz455` | `z4studios-com-hz455/` | `z4studios-com-hz455` | `z4studios-com-hz455-admin`, igual que foros |

- Certificados en `~/.ssh/*-cert.pub` (`ssh-keygen -Lf` para ver la caducidad); solo valen desde 54.38.78.60. `agent-*`: hasta el 5-ene-2027. `admin-*`: ninguno desde el 7-dic (borrados de hz498); Carlos los firma por tarea, con la duración que decida.
- **sshfs solo para editar.** Leer y buscar, por `ssh` en el servidor: `grep -r` en `themes` de staging tarda 132 s por sshfs y 0,1 s por ssh (6-dic-2026).
- Montar staging: `sshfs staging-hz499:/z4/web ~/mnt/staging-hz499 -o 'sftp_server=/usr/bin/sudo -n -u www-data /usr/lib/openssh/sftp-server,reconnect,ServerAliveInterval=15'`; desmontar: `fusermount3 -u ~/mnt/staging-hz499`.
- Root por docker (staging, foros, resources, hz455): `docker run --rm --pull=never --privileged --pid=host --entrypoint nsenter <imagen local> -t 1 -m -u -i -n -p -- <orden>`. Imágenes: `androidforos-web:latest`, `akeeba-cron-2-cron-akeeba`, `php:8.3-fpm`; en staging, `wordpress:php8.3-fpm`. **Lo que Carlos me encarga en un servidor con certificado `admin-*` vigente lo hago yo por esta vía, sin pasarle comandos de sudo** (7-dic-2026: le pasé a Carlos los comandos para instalar un script en staging, y la vía docker estaba ahí). **Sin `admin-*` vigente, tampoco le paso comandos de sudo: le pido permiso y le doy el `ssh-keygen -s` listo para firmar un `admin-<srv>` corto (p. ej. 15 min), y lo hago yo** (Carlos, 8-dic-2026). CA actual, en su Mac: `~/.ssh/z4-ca-usuarios`. Al terminar, borro el certificado de `~/.ssh/`. Si `akuario` sale de `docker` (hallazgo del 7-dic en `.claude/pendientes.md`), esta vía se acaba. Un `find /` en hz455 tarda unos 6 min: lanzarlo con `nohup` en el servidor, no colgado de la conexión.

## Edición directa en Docs (sección N del global)
- [Protocolo de alta de servidores](https://docs.google.com/document/d/1D6YHZltvRB799abeK1seFcOSpnzEvn4syi4x-4xlu-0/edit): edición directa (`z4-gdocs-entrada.py --editar`), OK de Carlos del 6-dic; sigue siendo editable en la unidad compartida (comprobado el 7-dic).
- [agent-hz498](https://docs.google.com/document/d/1bTOruymQKUkge2nZ1WUw-1mAf6yYc1b2fRK2iVbyKa4/edit): desde el 7-dic, en la unidad compartida, `update_doc` en modo EDIT da «Permission denied»: sugerencias.
- [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0): **Claude es editor; se edita con el conector de Sheets** (Carlos, 7-dic). El `canEdit: false` de Drive solo dice lo que puede hacer la herramienta de Drive, no Sheets ni Docs.

## Reglas para todos los servidores
- **Producción** (foros, resources, z4studios-com y hz492): nada que cambie sin OK de Carlos. Nada de reinicios ni `apt autoremove` como arreglo; `apt`, `ufw`, cron, permisos y cualquier cambio en `/etc`, con OK.
- **Acceso:** el plan de lectura y de sudo por certificado está en `.claude/pendientes.md` («Arquitectura de acceso»), por decidir con Carlos. Hasta entonces, nada de root por el grupo docker en producción (Carlos, 7-dic: «chapuza»).
- **Varias sesiones a la vez en hz498:** commit solo de lo tuyo, fichero a fichero. Si `sync.sh` se niega por cambios sin commit de otra sesión, no los toques: espera o avisa.

## Respaldo
`~/claude-config` (GitHub `jkarlosb/z4stack-claude-config`, deploy key `~/.ssh-deploy/z4stack-claude-config`, la misma que usaba foros-hz470). `.servidor` = `agent-hz498`; proyectos en `agent-hz498/proyectos.txt`. Tras cambiar un CLAUDE.md o un `.claude/*.md`: `~/claude-config/sync.sh` (y `--si "mensaje"`, push autorizado).

## Nunca
- Tocar prod `hz492` (`pr-prnoticias-hz492`) sin Carlos presente: portero y llaves de escritura por tarea.
- Borrar los chats traídos de staging y foros (`~/traspaso/`, y en cada servidor `/root/z4-claude-<servidor>-20261206`) antes del 5-ene-2027.
- Subir chats a git: van por `scp` (llevan secretos).

## Estado
- **IMPORTANTE, sync pendiente (8-dic, 04:20):** `~/claude-config` tiene sin subir el commit `bfbae78` (vigilante de OVH sin UK ni Irlanda) y, sin copiar, los cambios de este CLAUDE.md y de `staging-hz499/.claude/pendientes.md`. `sync.sh` se paraba por `agent-hz498/scripts/z4-alta-agent-root.sh` sin commit, de otra sesión. La primera sesión que pueda: `~/claude-config/sync.sh` y, si solo enseña eso, `sync.sh --si "docs: vigilante OVH sin UK ni Irlanda y regla del admin-* corto"` (push autorizado). Después, borra esta línea y vuelve a hacer sync.
- Alta de agent-hz498: avance, lo que queda y el plan en `.claude/pendientes.md` (aquí).
