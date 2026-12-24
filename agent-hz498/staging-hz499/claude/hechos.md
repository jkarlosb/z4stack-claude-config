# Hechos comprobados — staging-hz499

Se lee bajo demanda (puntero en el CLAUDE.md). Lo que está aquí no hay que volver a descubrirlo. Las rutas son de staging-hz499 (o de prod `hz492`, donde se diga).

## `z4-evidencias.sh` y `z4-drive.sh`
- **El script se ejecuta con `sudo`**, igual que el original. Sin root falla el montaje de Drive (`/z4/remote/maint/mount` es de `root:root`) y también `umount`.
- **Imágenes Docker:** `node:16.16.0-alpine3.15` (trae Chromium 99) y `rclone/rclone:1.58.1`. Puppeteer es la 15.5.0 (versión del lock).
  - `node:22.16.0-alpine3.21` (Chromium 136) **no funciona** con Puppeteer 15: falla con `Target.setAutoAttach: Target closed`. Actualizar Node exige actualizar también Puppeteer y el lock (tarea aparte).
- **npm 8 (Node 16)** ejecuta `npm run` con el **UID del propietario de `testweb/`**, aunque el contenedor corra como root. Por eso `testweb/` debe pertenecer a quien lanza el script (cambio 1).
- **Usa `npm install`, no `npm ci`:** `npm ci` borra `node_modules` y vuelve a descargar el Chromium de Puppeteer en cada ejecución.
- **`docker run` debe llevar `-it`:** con solo `-i`, Ctrl-C no detiene el contenedor.
- **WP-CLI** `wp user get … --fields=roles --format=json` devuelve los roles como **texto** (`"editor"` o `"editor, author"`), no como lista.
- **En staging, el login de admin siempre falla:** el usuario temporal se crea en el WordPress de staging, pero el navegador va a producción. Esperado; queda en `errores-manual.txt`. Riesgo: cada intento es un login fallido contra producción y Solid Security podría bloquear la IP del staging. No lances `--capturas` en bucle.
- **2FA:** el protocolo de staging lo deja desactivado, así que aquí el script no lo toca. En producción lo desactiva para todo el sitio y lo reactiva después (garantizado por `trap`, una verificación con 3 reintentos y un tiempo máximo del navegador de 1200 s).
- **`compare.js`:** si antes y después tienen distinta altura, falla con «Image sizes do not match» y aun así termina con código 0 (jul-2025: 8 de 16 capturas sin comparar). Mejora apuntada (pendientes).
- **`rclone_log.txt`** tiene errores antiguos («Shared drive not found»), pero la subida del 17-nov a las 15:00 funcionó.
- **Enlace de Drive:** `rclone lsjson --stat z4maint:<dominio>/<fecha>` trata esa carpeta como raíz y **no devuelve ID**. Hay que listar la carpeta padre: `lsjson --dirs-only z4maint:<dominio>` y coger la entrada cuyo `Name` es la fecha (cambio 16).
- **Lazy load (WP Rocket):** `fullPage` no hace scroll; esperar más no sirve: hay que recorrer la página antes de capturar (cambio 13).
- **Cookies en prnoticias:** el plugin usa `button.wcc-btn-accept[data-tag="accept-button"]`. `#wt-cli-accept-btn` ya no existe, pero se mantiene para otras webs (cambio 14). Para capturar el banner hace falta un contexto de incógnito (las pestañas comparten cookies).
- **PageSpeed (web):** con el user-agent «HeadlessChrome», Google responde **429 «Sorry...»** y la web muestra «Unable to resolve»; con el user-agent normal funciona. URL: `https://pagespeed.web.dev/analysis?url=<url codificada>&form_factor=mobile` (redirige a `/analysis/<web>/<id>`; con `form_factor=desktop`, el mismo informe en escritorio) (cambio 15). La API sin clave tiene la cuota diaria agotada; la que usamos lleva clave.
- **PageSpeed, informe listo:** los gauges existen con ancho 0 mientras analiza, y el de escritorio llega antes. Esperar al gauge «Performance» pintado (ancho > 0) y sin barra de carga (cambio 20).
- **Pingdom:** no bloquea el navegador automatizado. La ubicación por defecto cambia entre cargas: elegir Germany en `app-select` (`div.option`) y verificarlo. Resultado en unos 15 s (cambio 19).
- **Timeout de navegación:** algunas páginas de producción tardan más de 30 s (`categoria-marketing` el 17-nov). Es el límite por defecto de Puppeteer, sin cambiar (cambio 23, pendiente).
- **Drive:** `z4maint:` es la unidad compartida **«Mantenimientos»** (`team_drive` en `rclone.conf`; `root_folder_id` vacío). `rclone backend drives z4maint:` devuelve su nombre.
- **rclone 1.58.1 no da el nombre de una carpeta a partir de su ID:** `lsjson --stat` devuelve `Name` vacío y no existe `backend query`. Listar toda la unidad (`lsjson -R --dirs-only`) tarda unos 5 s con 500 carpetas; se descartó.
- **`--drive-root-folder-id ID`** al montar hace que esa carpeta sea la raíz. Funciona dentro de «Mantenimientos» y fuera, si la carpeta está compartida con la cuenta de servicio (prueba 19, 19-nov).
- **Zip en el montaje de rclone (sin caché):** no se puede escribir directamente (deducido, sin probar); por eso `z4-drive.sh` solo tiene `--tar`. `zip` no está instalado.
- **`read -p`** no muestra la pregunta si la entrada no viene de una terminal; con `echo |` o `< /dev/null`, `z4-drive.sh` cancela con código 1.
- **Decisiones del 18-nov:** Chromium se sigue instalando con `apk` en cada ejecución (opción B, sin imagen propia); las credenciales de Drive se quedan en git como están; los `.bak*`, `.bck*` y `z4-diag.sh` sin seguimiento se dejan. **Comparación (decidido):** el técnico baja los tar de antes y después, los pasa a `.zip` y se los da a una IA con `/z4/web/maintenance/prompt-comparacion-ia.md`; `--comparar` sigue como estaba. `--pagespeed` incluye PageSpeed (API y web, móvil y escritorio) y Pingdom desde Alemania.
- `z4-drive.sh`: 19 de 19 pruebas reales correctas (detalle en el commit `8494762`); documentación en https://claude.ai/artifact/WAAYDQeK1ysT5PMCmDMCMU.
- **Commits en `/z4/web` (rama `prnoticias.com`):** `z4-evidencias.sh`: `6ad86a5`, `7b96164`, `1ed0634`, `90a4cd4` (prompt), `ebad449` (19), `9f24bf6` (20). `z4-drive.sh`: `74f268e`, `f8a1ee8`, `f40fe9b`, `456a937`, `55e95d9`, `0796ca2`, `8494762` (registro de las 19 pruebas).

### Cambios sobre el MVP
| # | Cambio |
|---|---|
| 1 | `testweb/` pasa a ser de quien ejecuta el script; comprueba los permisos de rclone y de los logs |
| 2 | `chown` de `screenshots/` al terminar cada contenedor |
| 3 | `npm install` en lugar de `npm ci` |
| 4 | `docker run -it` |
| 5 | Si falla `umount`, se intenta con `sudo umount` |
| 6 | La consulta del enlace de Drive (`lsjson`) se ejecuta con el usuario que lanza el script |
| 7 | Imagen Node original |
| 8 | Carpetas `capturas/` y `velocidad/` con limpieza independiente, más las rutas en `compare.js` |
| 9 | Tiempo máximo del navegador (1200 s) |
| 10 | `--group-add` para rclone |
| 11 | Imagen rclone original |
| 12 | Lectura del rol como texto |
| 13 | Scroll de la página antes de cada captura (lazy load) |
| 14 | Selector nuevo del banner de cookies, más `home_cookies.png` y `home_mobile_cookies.png` (contexto de incógnito) con el banner |
| 15 | PageSpeed web: user-agent normal, URL `/analysis`, se espera a ver el informe, hasta 3 intentos, `pagespeed-mobile.png` + `pagespeed-desktop.png` + `pagespeed-informe-url.txt`; si falla, `pagespeed-ERROR.png` |
| 16 | Enlace de Drive: ID tomado listando la carpeta del dominio |
| 17 | Drive: el tar solo incluye lo generado en la ejecución, como `evidencias-<fase>-HHMMSS.tar.gz` |
| 18 | Mensaje inicial de `screenshots.js` según el modo |
| 19 | Pingdom desde Alemania: `pingdom.png` + `pingdom-resumen.txt` en `velocidad/` (dentro de `--pagespeed`) |
| 20 | PageSpeed: el informe se da por listo solo con el gauge «Performance» pintado y sin barra de carga |
| A | Confirmación con ENTER al empezar |
| B | Contraseña aleatoria; si el usuario temporal ya existe, se recrea solo si tiene nuestro email |
| D | Comparativa PageSpeed antes/después |
| E | Comparación de las capturas de tablet |
| F | `tar` con listado de archivos (`czvf`) |
| G | Mensajes de error precisos |

## Servidor de staging
- **Acceso de Claude:** desde el 6-dic, akuario ya no tiene sudo sin contraseña (`z4-cierre-staging.sh` movió `/etc/sudoers.d/z4-akuario-nopasswd` a `/root/z4-claude-staging-hz499-20261206/`); `agent` solo tiene sftp como `www-data`. Root de Claude: `agent-root`.
- **Restos de Claude antiguos (14-dic, 18:4x, root `root-staging 20261214-1836`):** `/z4/CLAUDE.md`, `/z4/.claude/` y `/z4/claude/` movidos a `/root/z4-claude-restos-20261214/` (700; nada los usaba). Deshacer: `mv` de vuelta a `/z4/`.
- **Vigilante de OVH quitado (14-dic, 18:4x, mismo root; descartado por Carlos el 13-dic):** el script coincidía con el del repo (`493f9f4b…`); copia de los 6 ficheros en `/root/z4-baja-vigilante-ovh-20261214/vigilante.tgz` + `SHA256SUMS`. Deshacer: `tar xzf /root/z4-baja-vigilante-ovh-20261214/vigilante.tgz -C /`.
- **El cierre del 6-dic se ejecutó** (comprobado el 14-dic): no está `/usr/local/sbin/z4-traspaso-claude.sh` ni su línea en sudoers.
- **`ubuntu` bloqueado (7-dic):** `usermod -L -e 1`; `90-cloud-init-users` guardado en `/root/z4-ubuntu-20261207/`; no se borra para no dejar un uid huérfano.
- **El linger de akuario sigue activo** (era para `claude-rc`, ya desinstalado); se deja a propósito: quitarlo podría parar procesos de akuario (7-dic).
  - Las 5 líneas de arriba (restos de Claude, vigilante, cierre del 6-dic, `ubuntu` y linger), escritas en la limpieza del 14-dic: sesión «Limpieza cerebro aplicación», https://claude.ai/code/session_01RiKWLnagWQ6C1hUBP4SNkz, id local bfcad60a-c816-538f-bdaa-37dffcd366bb.
- **Yago (3-dic):** sin usuario, sin grupos y sin su huella en ningún `authorized_keys`. **`macconian` (Maka) bloqueado el 3-dic** (decisión de Carlos): `usermod -L -e 1`, fuera de `sudo` y `docker` (sigue en `www-data`), `authorized_keys` vacío (su clave era `SHA256:mMJI4jQn…`). Copia en `/root/z4-baja-macconian-20261203/`. Deshacer: `usermod -U -e '' macconian`, `gpasswd -a macconian sudo`, `gpasswd -a macconian docker` y volver a copiar `authorized_keys`. Su home sigue ahí (incluye un `id_rsa`). Un glob `/home/*/.ssh/…` sin root no ve los home cerrados: buscar con `sudo find / -xdev -name 'authorized_keys*'`.
- **Limpieza de disco (3-dic):** de 107G (69 %) a 32G (21 %): imágenes sin etiqueta y caché de build, `node:22`, `golang:latest`, `mysql:8.4.0`, `mysql:8.4.0-oraclelinux8`, `php:7.3`, `redis:alpine`, contenedores parados `hardcore_hypatia` y `strange_chebyshev`, journal (hasta 500M), binlogs anteriores a `binlog.000013`, dumps del 8-abr y herramientas de Maka (`vip-cli`, `go-search-replace`), `/home/akuario/web-20260922-194440.tgz`, `uploads-2026-09.tar.gz`, `/z4/web.backup` y `/z4/web.backup2`. Se dejaron `z4proftest-*`, `redis:5.0.1` (lo usa `config/redis/Dockerfile`) y las imágenes de `z4-evidencias.sh`.
- **Staging no deja salir correo desde los contenedores** (a propósito): las reglas `DOCKER-USER` de `/etc/ufw/after.rules` solo dejan conexiones TCP nuevas a 80 y 443 desde `br+`/`docker0` hacia `ens3`; el resto, `REJECT`. Desde el host sí sale. Documentado en el doc del servidor de staging («UFW e iptables»).
- En staging, `usados + disponibles ≈ tamaño` en `df`: parece que ext4 no tiene bloques reservados (deducido; se confirma con `sudo tune2fs -l /dev/sda1 | grep -i 'reserved block count'`).
- El shell de `akuario` tiene `COMPOSE_FILE` definido: `docker compose config` sin `-f` carga la config real (con secretos).
- Compose (v2.30.2 en staging, v2.27.0 en prod) lee bien los comentarios en línea del `.env` (`VAR="valor" # comentario`).
- **Git:** `git fetch` desde staging falla (`Host key verification failed` contra `resources.z4studios.com:22922`); el `origin/master` local sigue en `5092e3a` y la rama `master` **local** está desactualizada (sigue con `no-reply@`): comparar siempre con `origin/master`. La huella ED25519 del servidor git verificada en hz455 empieza por `Y7yamP…`. `resources.z4studios.com`, `hz401.z4st.com` y `git.cookinapps.com` son la misma máquina (resources-hz458). gitweb pide usuario: `http://hz401.z4st.com:22923/?p=z4stackweb.git;a=blob;f=scripts/z4-alerta-disco.sh;hb=refs/heads/prnoticias.com`.

## Correo del stack
- `send-email.sh` (backups) y `check-certs.sh` (certificados) envían con `openssl s_client -starttls smtp` a `ssl0.ovh.net:587` y no leen las respuestas SMTP: un fallo pasa desapercibido (`s_client` cierra al acabarse la entrada y sale con 0). Con `servidor@` sí llega (prueba a tech@ desde staging, 26-nov). Para probar una credencial sin enviar nada: `curl --ssl-reqd -K - -X NOOP smtp://ssl0.ovh.net:587` (250 = correcta, 535 / exit 67 = rechazada). En `origin/master` existe `scripts/check-disk-space.sh` (aviso por bytes libres, sin uso).
  - Sin `-quiet`, `s_client` interpreta `Q` y `R` al principio de un bloque de entrada; `k`/`K` solo con TLS 1.3 (OVH negocia 1.2). El cuerpo de los avisos lleva hasta 1000 líneas de log: riesgo bajo.
- **Credencial `servidor@z4studios.es`** en `/etc/z4/alertas-smtp.conf` (root 600, fuera de git): la usan la alerta de disco de staging, prod `hz492` y `pr-diazaparicio-hz441` (copiada el 11-dic), desde el 22-dic-2026 `iap-hz512` y desde el 24-dic `z4studios-com-hz455`. Si se cambia, actualizar los cinco; la clave está además escrita en `config/backups-gdrive/scripts/send-email.sh` y `scripts/check-disk-space.sh` del repo de z4stack.
- **Alerta de disco** (`z4-alerta-disco.sh`, commit `205551e`, solo en la rama `prnoticias.com`; umbral `${1:-75}`, el script no se edita): cron `/etc/cron.d/z4-alerta-disco` (cada 15 min), log `/var/log/z4-alerta-disco.log` (solo escribe cuando avisa o falla), estado `/var/lib/z4-alerta-disco` (se borra solo al bajar del umbral). Staging probado el 25-26-nov; prod con umbral 50 desde el 27-nov (sha256 `e7ac253d…`, igual en staging, prod y hz441). Documentación de uso: [Docu sobre funcionalidad alerta](https://docs.google.com/document/d/1-QoYI1P1aXvNQfysgoWO1KSW3AVZL59vaMI9WypbHY4); registro en z4stack → Historial (entrada del 24-nov).
- Contenedores en prod: `backups` (cron generado por `docker-entrypoint.sh` desde los `Z4_BCK_*_CRON` del `.env`; keepalive el día 1 a las 03:00, sin log), `certs` (`check-certs.sh` a las 08:00, avisa con 10 días o menos) y `cron`. En staging no corren. En prod, `backups` y `certs` llegan a `ssl0.ovh.net:587` (26-nov).
  - `check-certs.sh` se monta en `certs` como **archivo suelto**: tras un `git pull` el contenedor sigue viendo el viejo hasta `docker restart certs`. `backups` monta `/z4/web` entero y no tiene ese problema.
  - `shellcheck` marca como error `let DIFF_DAYS=(…)` de `check-certs.sh`, pero bash la ejecuta bien.
  - Remitente `servidor@` en `origin/master` desde `d774ec2`; la rama `prnoticias.com` lo trajo en `2fdaddf` (26-nov; antes usaba `no-reply@`, que daba 535).
  - Desde el 26-nov (`9baadf4`), `do-backup.sh` ya no escribe contraseñas en `backups.log` (comprobado el 5-dic: `-p***` 72 veces, 0 sin tapar).

## Producción y mantenimiento con swap
- `rsync_z4web` excluye `data/binlog.*`, `logs/`, `cache/`, `wp-content/cache/`, `uploads/` (van con `cp -al`), `updraft/`, `maintenance/backups/` y los backups de iThemes. Tras el swap, eso solo existe en `/z4/web.original`: al borrarla se pierde (24-nov se perdieron así los backups locales y los binlogs).
- Los enlaces duros (`cp -al`) no ocupan espacio extra, y borrar uno no libera nada mientras quede otro.
- MySQL 8.0.29 tiene los binlogs activos: ficheros de 1 GB y, por defecto, 30 días (`binlog_expire_logs_seconds` comentado en `config/mysql/conf.d/z4stack-mysql.cnf`). En staging, formato ROW con imagen FULL y sin réplicas. **Los binlogs solo se purgan al rotar o al arrancar MySQL** (en staging seguían los de sep-oct porque `binlog.000013` llevaba abierto desde el 4-oct sin llegar a 1G). **MySQL 8.0 no tiene límite de tamaño total de binlog** (`binlog_space_limit` es de Percona, `max_binlog_total_size` de MariaDB; bug #66733 abierto; manual de MySQL 8.0, 24-nov).
- La imagen `mysql:8.0.29` no trae `mysqlbinlog`. Para saber qué tabla genera el binlog, con el fichero `F` (p. ej. `binlog.000473`):
  `sudo docker exec db sh -c 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" -NBe "SHOW BINLOG EVENTS IN \"'$F'\""' 2>/dev/null | awk -F'\t' '$3=="Table_map"{t=$6; sub(/.*\(/,"",t); sub(/\).*/,"",t)} {b[t]+=$5-$2} END{for(k in b) printf "%8.1f MB %s\n", b[k]/1048576, k}' | sort -rn | head -12`
  Probado en staging: 9 s con 672 MB.
- Con el disco lleno, MySQL no puede escribir temporales («table … is full», ERROR 1114): transacciones abiertas, `Lock wait timeout` (en `user_hit_count` de ManageWP y en las metas de visitas), CPU casi a 0 y la web cae (24-nov). MySQL no usa el 5 % reservado de ext4. En prod (`/dev/md3`, 878G) hay 44,6 GiB reservados (5 %; `-m 1` no aplicado, 27-nov).
- Redis en prod: contenedor `ocache`, `redis:7.4.11-alpine`, con `--save "" --appendonly no --maxmemory 4gb --maxmemory-policy allkeys-lru`; solo prefijo `wp`. Drop-in en `httpdocs/wp-content/object-cache.php`.
- Redis Object Cache, según sus desarrolladores: WordPress invalida solo y vaciar la caché al publicar está desaconsejado. Si solo se arregla vaciándola, el tema o un plugin es incompatible y su grupo va en `WP_REDIS_IGNORED_GROUPS`. Último recurso: vaciado horario por WP-Cron. En staging la cadena es WP Rocket + Cloudflare (mu-plugin `z4-cf-bucket-tablet.php`) + Redis; `jnews-view-counter` usa el grupo `jnews-view-counter`.

## Prod PR (`hz492`)
- **Redis desactivado** (`wp redis disable`; drop-in sin instalar; `ocache` sigue en marcha). Con Redis, las noticias nuevas no aparecían; la causa está sin encontrar. El mu-plugin que vacía la caché al publicar está descartado (no se quieren parches). Decisión pendiente: pendientes → «Redis».
- **Elementor y binlogs, cerrado (24-nov):** la opción `elementor_atomic_cache_validity__popup-trigger-styles-related-posts` (clase `Popup_Trigger_Styles` de Elementor Pro) se reescribía entera con cada post sin caché (8,7 MB de binlog por `UPDATE`). Borrarla sin más empeora (vuelve a crecer). El mu-plugin `z4-elementor-popup-cache-nowrite.php` impide reescribirla (filtro `pre_update_option_<opción>`) y la opción está borrada. El binlog crece ~1,4 MB/min.
  - Retención: `SET PERSIST binlog_expire_logs_seconds=604800` (7 días), en `/z4/web/data/mysqld-auto.cnf`, que manda sobre `z4stack-mysql.cnf`. Deshacer: `RESET PERSIST binlog_expire_logs_seconds`.
  - En cada mantenimiento hay que revisar los bugs elementor#37781, #37016 y #35268 (lo dice la ficha); el PR #37838 solo evita reescribir cuando no hay cambios.
  - Para identificar opciones así: tamaño de los eventos `Update_rows` de `wp_options` + las opciones más grandes medidas dos veces, con 60 s entre una y otra.
