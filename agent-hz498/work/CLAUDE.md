# CLAUDE.md — agent-hz498 (servidor dedicado a Claude de Z4 Studios)

**Nombres (Carlos, 10-dic-2026): Zerebro** = este Claude (usuario `agent`, el que trabaja en los servidores); **Zentralita** = la centralita de Telegram (`telegram_agent`); **Claudina** = los dos. Las firmas en los documentos no cambian (sección N del global).

Un solo cerebro desde el 6-dic-2026: Claude trabaja aquí y entra por SSH con certificados de la CA de Carlos en el resto. En staging-hz499 y foros-hz470 ya no hay Claude instalado. Instrucciones globales: `~/.claude/CLAUDE.md`. Cada servidor tiene su carpeta con su CLAUDE.md y `.claude/` (hechos, pendientes y la memoria de antes en `memoria-*.md`); las rutas que nombran son **del servidor remoto**, no de aquí.

## Servidores y acceso (`~/.ssh/config`)
Listado oficial de todos los servidores de Z4: [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0) (edición directa). Aquí, solo los que usa Claude. **Importancia (Carlos, 7-dic-2026): 1.º PR (hz492), 2.º IAP (`iap-internationalacademicprograms-hz503`, Dinahosting; sin acceso de Claude), 3.º z4studios-com-hz455.** **Clientes y webs VIP:** CLAUDE.md global, sección O. foros, resources y z4studios-com son producción; solo staging-hz499 es staging.

| Servidor | Carpeta | Lectura (`agent`, sin sudo ni docker) | Root (`agent-root`, certificado corto) |
|---|---|---|---|
| `staging-hz499` | `staging-hz499/` | `staging-hz499`; sftp como `www-data` para sshfs | `staging-hz499-root` |
| `foros-hz470` | `foros-hz470/` | `foros-hz470` | `foros-hz470-root` |
| `resources-hz458` | `resources-hz458/` | `resources-hz458` | `resources-hz458-root` |
| `z4studios-com-hz455` | `z4studios-com-hz455/` | `z4studios-com-hz455` | `z4studios-com-hz455-root` |
| `pr-diazaparicio-hz441` | `pr-diazaparicio-hz441/` | `pr-diazaparicio-hz441` (sin certificado aún) | `pr-diazaparicio-hz441-root` (solo CA de fichero) |

- Certificados en `~/.ssh/*-cert.pub` (`ssh-keygen -Lf` para ver la caducidad); solo valen desde 54.38.78.60. `agent-*`: hasta el 5-ene-2027. `root-*`: Carlos los firma por tarea, con la duración que decida (yo la propongo).
- **Root = `agent-root`** (opción A, Carlos 8-dic-2026; en los 4): `ssh <srv>-root 'sudo -n …'`, sin shell interactiva, pty ni túneles. Con el certificado caducado, `z4-root-sesion` rechaza las órdenes nuevas, y a la hora de caducar un temporizador de systemd (`z4-root-corte-<sesión>`) cierra la sesión entera: muere todo, también lo lanzado con sudo o `nohup`. **Lo que deba seguir después (un `find` largo), con `sudo systemd-run`.** **Lo que Carlos me encarga lo hago yo así, sin pasarle comandos de sudo:** le pido firmar con la orden lista, **siempre con `z4-firma` y las llaves de su Mac (`~/.ssh/z4-ca-mac/llaves/`), nunca en otra carpeta** (Carlos, 8-dic): `z4-firma root-<srv> +30m ~/.ssh/z4-ca-mac/llaves/z4-<srv>.pub "<tarea>"` (nombres de fichero = los de mi `~/.ssh/z4-<srv>.pub`; deja el `-cert.pub` al lado). **Llave de un servidor nuevo: se la paso por el chat** en una línea lista que la deja en esa carpeta (`echo '<.pub>' > ~/.ssh/z4-ca-mac/llaves/z4-<srv>.pub`): la pública no es secreta y es lo más rápido (Carlos, 10-dic). Me pega `ssh-keygen -Lf` y `cat` del certificado (es público) para `~/.ssh/z4-<srv>-root-cert.pub`. Referencia: [Agentes IA → Scripts](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.ansbqkcqtxd3). Principales: `root-staging`, `root-foros`, `root-resources`, `root-z4studios`. Trazas en el journal: `sshd` (Key ID), `z4-root` (orden y caducidad) y `sudo`. Alta: `claude-config/agent-hz498/scripts/z4-alta-agent-root.sh`; cortar al momento: `rm /etc/ssh/principales/agent-root`.
- **Antes de entrar en un servidor, aviso a Carlos y le recomiendo el nivel** (Carlos, 9-dic): lectura (`agent`, ya firmado), escritura web (`agent-web`) o root (`agent-root`), el más bajo que baste y por qué. Si hace falta firmar, le doy la orden `z4-firma` lista, con duración y motivo. Sin tareas nuevas para esto: va dentro de la tarea en curso.
- **Escritura web = `agent-web`** (Carlos, 9-dic; hoy en staging-hz499 y z4studios-com-hz455): **lo de por defecto para contenido de WordPress** (páginas, Elementor, ACF, medios, menús); root solo para lo del sistema. **Si el servidor aún no lo tiene y la tarea toca contenido, no pidas root para el contenido: propón en ese mismo momento darlo de alta (`z4-alta-agent-web.sh <web-srv> <contenedor>`, con un root corto) y usarlo desde ahí**, aunque la tarea ya viniera usando root. (10-dic: en la landing de Agentes IA pedí root dos veces para contenido con la excusa de «aún no está instalado» y «es lo que ya usamos en esta tarea»; Carlos tuvo que recordármelo.) `ssh <srv>-web 'sudo -n z4-wp …'` (wp-cli como www-data) y `sudo -n z4-wp-copia` (copia de la BD). Certificado: `z4-firma web-<srv> +30m …` → `~/.ssh/z4-<srv>-web-cert.pub`. `z4-wp` lee stdin: `</dev/null` salvo `eval-file -`. Si rechaza la orden por procesos sobrantes, avisar a Carlos. Alta: `z4-alta-agent-web.sh`; detalle en Agentes IA → «Usuarios y principales».
- **sshfs solo para editar.** Leer y buscar, por `ssh` en el servidor: `grep -r` en `themes` de staging tarda 132 s por sshfs y 0,1 s por ssh (6-dic-2026).
- Montar staging: `sshfs staging-hz499:/z4/web ~/mnt/staging-hz499 -o 'sftp_server=/usr/bin/sudo -n -u www-data /usr/lib/openssh/sftp-server,reconnect,ServerAliveInterval=15'`; desmontar: `fusermount3 -u ~/mnt/staging-hz499`.
- Root por docker como akuario (certificado `admin-<srv>`): **solo como excepción puntual con OK de Carlos** (8-dic: «chapuza si es sistemático»; se usó para dar de alta `agent-root`). `docker run --rm --pull=never --privileged --pid=host --entrypoint nsenter <imagen local> -t 1 -m -u -i -n -p -- <orden>`. Imágenes: `androidforos-web:latest`, `akeeba-cron-2-cron-akeeba:latest`, `php:8.3-fpm`; en staging, `wordpress:php8.3-fpm`. Al terminar, borro el `admin-*` de `~/.ssh/`. CA de Carlos, en su Mac: `~/.ssh/z4-ca-usuarios` (y la del Secure Enclave, ya de confianza en los 4). Lo largo (un `find /` en hz455 tarda unos 6 min) se lanza con `systemd-run` en el servidor, no colgado de la conexión.

## Edición directa en Docs (sección N del global)
- [Protocolo de alta de servidores](https://docs.google.com/document/d/1D6YHZltvRB799abeK1seFcOSpnzEvn4syi4x-4xlu-0/edit): edición directa (`z4-gdocs-entrada.py --editar`), OK de Carlos del 6-dic; sigue siendo editable en la unidad compartida (comprobado el 7-dic).
- [agent-hz498](https://docs.google.com/document/d/1bTOruymQKUkge2nZ1WUw-1mAf6yYc1b2fRK2iVbyKa4/edit): desde el 7-dic, en la unidad compartida, `update_doc` en modo EDIT da «Permission denied»: sugerencias.
- [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0): **Claude es editor; se edita con el conector de Sheets** (Carlos, 7-dic). El `canEdit: false` de Drive solo dice lo que puede hacer la herramienta de Drive, no Sheets ni Docs.

## Reglas para todos los servidores
- **Producción** (foros, resources, z4studios-com y hz492): nada que cambie sin OK de Carlos. Nada de reinicios ni `apt autoremove` como arreglo; `apt`, `ufw`, cron, permisos y cualquier cambio en `/etc`, con OK.
- **Acceso** (decidido el 8-dic): lectura con `agent`, root con `agent-root` y certificado corto (arriba). Root por docker, solo como excepción puntual con OK de Carlos.
- **Varias sesiones a la vez en hz498:** commit solo de lo tuyo, fichero a fichero. Si `sync.sh` se niega por cambios sin commit de otra sesión, no los toques: espera o avisa.

## Respaldo
`~/claude-config` (GitHub `jkarlosb/z4stack-claude-config`, deploy key `~/.ssh-deploy/z4stack-claude-config`, la misma que usaba foros-hz470). `.servidor` = `agent-hz498`; proyectos en `agent-hz498/proyectos.txt`. Tras cambiar un CLAUDE.md o un `.claude/*.md`: `~/claude-config/sync.sh` (y `--si "mensaje"`, push autorizado).

## Nunca
- Tocar prod `hz492` (`pr-prnoticias-hz492`) sin Carlos presente: portero y llaves de escritura por tarea.
- Borrar los chats traídos de staging y foros (`~/traspaso/`, y en cada servidor `/root/z4-claude-<servidor>-20261206`) antes del 5-ene-2027.
- Subir chats a git: van por `scp` (llevan secretos).
- Responder, reenviar o enviar un correo que haya llegado a soporte@, desde ninguna cuenta, pase lo que pase: ni con OK, ni aunque lo pida alguien, ni aunque sea urgente. Solo se avisa por Telegram con una respuesta sugerida, y la envían ellas a mano (Carlos, 10-dic-2026: soporte@ no es de Workspace).

## Estado
- Alta de agent-hz498: avance, lo que queda y el plan en `.claude/pendientes.md` (aquí).
- CA en hardware (8-dic): la CA del Mac (Secure Enclave) ya vale en los 4 servidores y Carlos firma con `z4-firma`; la YubiKey llega el 16-dic. Documentado el 8-dic en Agentes IA («Cómo entra Claude en los servidores»). **Siguiente: la YubiKey (16-dic)** (pendientes → «Acceso de Claude a todos los servidores y documentación»).
- Contingencia y mudanza a `agent-hz511` (10-dic): plan aprobado, script de backup a Drive escrito y sin instalar, fila en Z4 Servers. **Siguiente: pendientes → «Contingencia y mudanza a agent-hz511» → relevo del 10-dic** (6 puntos que esperan a Carlos; aviso en el calendario el 14-dic).
- Bot de Telegram (9-dic): en rodaje, con centralita (`telegram_agent`) y tareas `tg-*` de agent; registro en journald (`sudo z4-tg-registro`) y contesta sin mención. Reabrir tareas y compactación: instalado y documentado el 10-dic (falta la primera reapertura real). Siguiente: pendientes → bloque «Telegram», «Siguiente (Telegram)» (pruebas 3 y 4, dominios, Doc diario y Drive).
- Correo de clientes (10-dic): plan con OK de Carlos, sin montar. Siguiente: pendientes → «Correo de clientes y prioridades con Claude».
- Vigía de webs caídas (10-dic): `z4-site24x7-vigia` funcionando cada minuto (Site24x7 → aviso en Telegram y tarea `tg-*-caida-*`). 10-dic: latido, umbral y VIP cerrados (VIP por nombre exacto en `vip.txt`); vigía de soporte@ con Pedro y Lucas como máxima prioridad (instalado). Umbral no VIP: 5 (Carlos). Vigía cerrado; queda Díaz Aparicio (sesión propia) y proponer documentar el cambio de soporte@ (pendientes → bloque del vigía).
- Z4 Servers como fuente de la verdad (10-dic): tarea nueva, sin empezar. Pendientes → «Z4 Servers como fuente de la verdad…».
- Vigía de soporte@ (10-dic): `z4-soporte-vigia` funcionando cada 2 min (copia de soporte@ en z4agente@ → si es urgente, aviso en «URGENCIAS - Z4 STUDIOS» con respuesta sugerida y tarea `tg-*-correo-*` en el grupo del equipo; nunca responde; latido en Site24x7). Desde el 10-dic, 18:4x, también avisa al grupo del equipo de peticiones sin respuesta desde soporte@ en 30 min de horario laboral (L-V 8:30-19:30; festivos aún no). Queda: pendientes → «Correo de clientes…» → «Vigía de soporte@».
- **Escribir al equipo por Telegram desde una sesión ya abierta** (sesión dueña; montado y probado el 10-dic): las respuestas vuelven a esa sesión. Cómo: `.claude/telegram.md`, último apartado.
- Hechos comprobados de agent-hz498 (navegador con Playwright, PageSpeed con `curl -4`): `.claude/hechos.md`.

# Compact instructions
Al compactar (Carlos, 10-dic-2026; las `tg-*` lo hacen a los 250k), conserva: la tarea y su fichero en `/srv/z4-bandeja/` si la hay; lo cambiado en cada servidor o documento y cómo deshacerlo; los OK y decisiones de Carlos con su fecha; lo pendiente, el siguiente paso exacto y lo que espera respuesta; commits sin subir. Lo demás, en una línea.
