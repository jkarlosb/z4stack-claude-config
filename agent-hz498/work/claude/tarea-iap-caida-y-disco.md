# Tarea: caída de IAP del 23-dic, git de IAP, rotación de registros y disco de z4studios

- Chat: «Caída IAP en nuevo server · 39ec675c», https://claude.ai/code/session_01RiKWLiabgWPi64EC53tUAM, `claude --resume 39ec675c-f0b1-5dd7-8d98-ca9314d12622`
- Actualizado: 24-dic-2026, 16:53. Último «Qué necesito de ti» usado: [11].
- Protocolos: [Rotación de logs Docker con Logrotate](https://docs.google.com/document/d/1nUK7ffkCy-NJvLrNoJP52oKAIm9k4D0oITYLZ_zRiVM/edit); disco: [Servidores & Cloud → «Qué hacer cuando se llena el espacio de almacenamiento»](https://docs.google.com/document/d/1c64ouibsUl_8E22v87xhRqrzJJCd4kXi2la2x2qiY_w/edit#heading=h.4jn50vfwrwlt), que enlaza [Docker → «Liberar espacio en disco»](https://docs.google.com/document/d/1P2nyaOeTOyYdoZkWW4enKdfnaLuentieLi5REVnnitY/edit#heading=h.oxbjxx5ngpys). Skills: `z4-incidente`, `z4-probar-scripts`; de disco no hay (propuesta a Carlos en [6]).

## Objetivo y alcance
Cerrar los cabos de la caída (push de IAP, rotación) y decir a Carlos qué ocupa el disco de z4studios-com-hz455 y cómo liberar espacio.

## Aprobado por Carlos (24-dic)
- Llave del git solo para iap-hz512: «1. Hecho» (la creó él, con frase).
- Plan de rotación de `nginx_access.log`: «2. Ok» (primero staging, después z4studios-com-hz455).
- Disco de z4studios: «mira qué ocupa el disco […], sin borrar nada». Solo medir y proponer.
- «No pises lo de otra sesión, que está tocando tb por ahi.»

## Hecho
- Caída arreglada y documentada: pendientes → «Caída del 23-dic-2026».
- **Llave (03:25):** dada de alta en el git de resources-hz458 sin reiniciar el contenedor; deshacer: `/root/z4-copias/20261224-git-llave-iap/DESHACER.txt`. El git responde «Server accepts key» desde iap-hz512.
- **Rotación probada en staging-hz499 (03:26-03:31)** con ficheros de prueba; carpeta y contenedor de prueba, borrados. Si `z4logs.conf` no es de root (lo que pasa tras un `git pull` de akuario) o es 664, logrotate lo ignora con código 0. 8 rotaciones: bien. 2,4 GB: 16 s y otros 2,4 GB ocupados mientras tanto; con `delaycompress` no libera hasta la segunda. Apuntado en el protocolo de rotación (sugerencia, apartado 3).

## VÍA LIBRE REGLAS Z4 (Carlos, 24-dic, ~04:30, se va a dormir; lo lee mañana)
«pensaba que las copias de Z4 ya se subian al drive con el sostema de backups de z4stack, si es así quita las copias de updraft tb al drive o haz que se suban y no ocupen espacio. No tiene sentido backups en el servidor ocupando cuando tenemos drive». Solo z4studios-com-hz455. No cubre: borrar sin copia comprobada, push, reiniciar, otros servidores.
Respuestas a [6]: 1 push HECHO por Carlos; 2 sugerencias de resources aceptadas; 3 OK comprimir una vez; 4 rotación en PR «hazlo tú, o ya lo harás cuando puedas» (sin acceso a hz492: a pendientes); 5 firma (hasta las 04:57:05); 6 OK a protocolo de espacio y skill `z4-espacio-disco`, y OK a prohibir `docker system prune` (enseñar el diff antes de escribir instrucciones).
**ERROR MÍO, lo primero del mensaje:** dije que UpdraftPlus no tenía copia automática en Drive y que z4studios no subía nada. Falso desde el 19-dic: el contenedor `backups` sube la BD a Drive cada 4 h (33 copias). Matiz: los ficheros de la web aún no han subido nunca con el stack (cron el día 2 de cada mes; primera, 2-ene).

## Hecho en vía libre
- 04:32: `nginx_access.log` comprimido (sha256 igual): 2,4 GB → 212 MB, `/z4/web/logs/web/nginx_access.log.hasta-20261224.gz`; nginx reabierto sin perder líneas. Deshacer: `gunzip`. Disco 82 → 79 %.
- 04:32: servicio `z4-sube-copias` (`/root/z4-copias/subir-copias-20261224.sh`, registro `.log` al lado; NO borra): updraft (7,8 GB) y 3 `web-*.tgz` de `/z4/backups` (5,8 GB) a Drive, `z4remote:z4studios.com/20261224-0433-updraftplus-y-copias-a-mano`. A las 04:35 `copy updraft rc=0`; faltan copy backups y los dos check (md5).

- 04:37-04:41: subida terminada (79 ficheros, md5 iguales, 0 diferencias; 23 gz y 30 zip sanos; restauración NO probada). Borrados del servidor los 76 que estaban en Drive (3 fijos de updraft se quedan); UpdraftPlus a manual y sus 2 crons quitados. Disco 79 → **62 % (30 GB libres)**. `z4-caida-comprobar`: FUNCIONA (04:41). Deshacer y huellas: `/root/z4-copias/20261224-copias-a-drive/` (`DESHACER.txt`, `en-drive.md5`, `updraft-antes.txt`, `updraft_backup_history.json`).
- 04:41:57-04:45:06: primera copia de ficheros del stack en Drive (`httpdocs-20261224-044157.gz`, 2,4 GB). Descifrada desde Drive: 52.465 ficheros, los mismos que en el servidor. `z4-caida-comprobar` a las 04:47: FUNCIONA. **Objetivo de la vía libre cumplido.**
- Documentado (sugerencias; iap-hz512, edición directa): [Sysadmin Z4](https://docs.google.com/document/d/1Vqnx6rYYz3pYUHXPTNcvDStk4iK35OlV-d-QlMhRgbg/edit?tab=t.0#heading=h.qqljam4op2wg), [WEB Z4](https://docs.google.com/document/d/1_qWvjwbbAtdW3PzLUEmNSz7Z9YyG-mxzaHgrqzzg5Wo/edit?tab=t.0#heading=h.szgiz06v1pxm) y su ficha, [resources](https://docs.google.com/document/d/1PMGr0nY_rJB-Y3w-tWJ6EKcvIpvBUi3L3-UUscSLrqg/edit?tab=t.0#heading=h.ji7oz173typk), iap-hz512 (push hecho).

## PRIMERO (Carlos, 24-dic, tras leer [7]): que el error no se repita; [7] espera hasta cerrarlo
«Cada error que se comete debe ejecutarse unas acciones para prevenir»; «necesitamos un sistema que no falle cuando tengas que gestionar cientos de webs»; «céntrate en esto y una vez lo corrijamos, volvemos donde estábamos y te contesto a las preguntas».
Causa medida: el apunte del 17-dic seguía sin marcar como superado en pendientes, estado y Sysadmin Z4; leí `estado.md` con `cut -c1-400` y «B montado» estaba en el carácter 737; la columna «Backups» de Z4 Servers → Webs decía algo falso; y el vigilante de copias que Carlos pidió el 17-dic («muy muy importante») no se ha hecho. Corregidos los cuatro sitios (15:49), más la celda de IAP.
**[8]: Carlos, OK a 1 y 2 (24-dic, antes de las 15:55).** Skill `z4-error`, `errores.md`, frase del global y línea de `z4-relevo`: escritos. Hook: `claude-config/scripts/z4-hook-error.py` + `agent-hz498/scripts/z4-instala-hook-error.sh`, probado (9 casos; contra 1.844 mensajes finales pasados nombra error en 129 y devolvería 127), sin instalar (Carlos: dos órdenes en agent-hz498, están en la cabecera del instalador).
**Vigilante, escrito y probado en simulado (16:00), sin instalar.** En `claude-config/agent-hz498/scripts/`: `z4-copias-lista` (staging-hz499, root, cron 07:10; docker rclone `lsf`, deja `/var/lib/z4-copias/lista.tsv`), `z4-copias-vigia` + `.service` + `.timer` (agent-hz498, 08:20; escribe `~/work/.claude/copias-webs.md` y avisa en el General del equipo solo si cambia algo, si no puede leer la lista o si falla él) y `copias-webs.tsv` (43 webs con hosting en la hoja y 5 por confirmar: carpeta y máximo de días). Instalar y deshacer: cabecera de cada uno. Sin probar: rclone real (config montada en solo lectura), ssh a la lista y envío a Telegram. Si alguien para el temporizador de agent-hz498, no avisa: la tabla se queda con fecha vieja. Lo aprobado: (1) skill `z4-error` + hook Stop + registro `errores.md` + frase en el global; (2) vigilante diario de copias por web, leyendo Drive desde staging-hz499; (3) regla de «primero lo de hoy» en `estado.md` (skill `z4-relevo`).

## PLAN CAMBIADO (Carlos, 24-dic, 16:3x, respuesta a [9]): «No me convence, vamos a replantear el plan»
Quiere una ficha por web (como PR), siempre al día; un hook que obligue a mirarla antes de hablar o actuar sobre la web, y otro que, antes de acabar, obligue a documentar y a revisar la ficha. **Nada de [9] se instala (ni hook de errores, ni vigilante) hasta que decida.** [10]: fichas en Drive. **~16:50: Carlos prefiere `.md` en agent-hz498**; [11], sin OK aún (pendientes → «Una ficha por web»).
Medido (19 días): 92 pares chat-web con 3 o más ssh; en 39 se leyó su documento, en 11 antes de entrar (PR, la única con ficha propia: 3 de 4) y en 37 se escribió algo. 97 turnos con acceso estándar o root; en 58 no se escribió en ningún Doc. Ficha de PR: 37.000 caracteres.

## Siguiente paso exacto
Esperar su respuesta a [11]. Lo de [9], en pausa: con la firma `root-staging`, lanzar `z4-copias-lista` a mano, instalarlo con su cron, instalar el vigía y ver su primer aviso; probar el hook en vivo cuando Carlos lo instale; actualizar `errores.md` y `estado.md`; documentar en Agentes IA y en el doc de staging-hz499. Después, [7]: con lo que conteste a [7]: escribir los textos de `~/work/agent-hz498/20261224-espacio-disco/textos-propuestos.md` (protocolo y nota de Docker como sugerencia; regla y skill) y lo que apruebe del disco (firma `root-z4studios`). Después, cerrar la ficha de Telegram `20261224-0228-iap-caida-23dic.md`.

## Medido a las 04:28, para proponer (no tocar sin OK)
journal 4,1 GB: el 96 % son copias de auditd (que guarda lo suyo en `/var/log/audit`, 5 × 50 MB); en staging, foros y resources se cortó con `mask` de `systemd-journald-audit.socket`; primera entrada, 6-nov (hackeo del 2-dic). Docker: 7,4 GB en imágenes sin usar (30 sin etiqueta). `.vscode-server` de akuario (1,5 GB) y macconian (575 MB). Binlogs 4,4 GB (10 días). `/root/z4-nginx-20261218` 744 MB. Caché de la web: sin medir (tarda; quedaba corriendo).

## Espera a Carlos ([7])
1 copia de ficheros semanal; 2 journal; 3 imágenes de Docker; 4 `.vscode-server`; 5 textos del protocolo, la skill y la regla; 6 cambio sin commit de iap-hz512 (`config/mysql/conf.d/z4stack-mysql.cnf`, del 20-dic a las 20:27; el de los binlogs ya tiene commit, e039707: no se sabe qué es, hace falta root o el `git diff` de Carlos).
