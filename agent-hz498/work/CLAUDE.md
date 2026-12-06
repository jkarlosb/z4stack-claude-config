# CLAUDE.md — agent-hz498 (servidor dedicado a Claude de Z4 Studios)

Un solo cerebro desde el 6-dic-2026: Claude trabaja aquí y entra por SSH con certificados de la CA de Carlos en el resto. Instrucciones globales: `~/.claude/CLAUDE.md`. Cada servidor tiene su carpeta con su CLAUDE.md, `.claude/hechos.md`, `.claude/pendientes.md` y `memory/`; las rutas que nombran son **del servidor remoto**, no de aquí.

## Servidores y acceso (`~/.ssh/config`)
Listado oficial de todos los servidores de Z4: [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0) (edición directa). Aquí, solo los que usa Claude.

| Servidor | Carpeta | Host SSH | Notas |
|---|---|---|---|
| `staging-hz499` | `staging-hz499/` | `staging-hz499` (agent), `staging-hz499-admin` (akuario, root por sudo) | `/z4/web` montado con sshfs en `~/mnt/staging-hz499` como `www-data` |
| `foros-hz470` | `foros-hz470/` | `foros-hz470-admin` (akuario) | Producción. akuario: sudo con contraseña; root solo por docker con `--pull=never` |
| `resources-hz458` | (en `foros-hz470/`) | `resources-hz458-admin` (akuario) | Igual que foros |
| `z4studios-com-hz455` | (en `foros-hz470/`) | `z4studios-com-hz455-admin` (akuario) | Igual que foros |

- Certificados en `~/.ssh/*-cert.pub` (`ssh-keygen -Lf` para ver caducidad); solo valen desde 54.38.78.60.
- **sshfs solo para editar.** Leer y buscar, por `ssh` en el servidor: `grep -r` en `themes` de staging tarda 132 s por sshfs y 0,1 s por ssh (6-dic-2026).
- Montar staging: `sshfs staging-hz499:/z4/web ~/mnt/staging-hz499 -o 'sftp_server=/usr/bin/sudo -n -u www-data /usr/lib/openssh/sftp-server,reconnect,ServerAliveInterval=15'`; desmontar: `fusermount3 -u ~/mnt/staging-hz499`.

## Nunca
- Tocar prod `hz492` (`pr-prnoticias-hz492`) sin Carlos presente: portero y llaves de escritura por tarea.
- Borrar los chats traídos de staging y foros (`~/traspaso/`) antes del 5-ene-2027.
- Subir chats a git: van por `scp` (llevan secretos).

## Estado
- Alta de agent-hz498, pasos 6-9: progreso y siguiente paso en `.claude/pendientes.md` (aquí).
- `~/claude-config`: copia de `jkarlosb/z4stack-claude-config` (`19b473a`), `.servidor` = `agent-hz498`. Sin deploy key todavía: `sync.sh` no puede hacer push.
