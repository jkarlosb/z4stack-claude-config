# CLAUDE.md — Script de evidencias de mantenimiento Z4 (servidor de STAGING)

## Qué es esto
Este archivo vive en `/z4/CLAUDE.md`, fuera de `/z4/web`, para que no lo borre la sincronización de prod a staging. Todas las rutas son absolutas. `testweb/` significa `/z4/web/maintenance/testweb/`.

Estamos sacando de `auto-maint.sh` un script independiente, `z4-evidencias.sh`, que hace **capturas de pantalla, PageSpeed, comparación de capturas y subida a Google Drive** para los mantenimientos web en z4stack. Se trabaja en el servidor de **staging**, cuyo nombre clave en Z4 Studios es **`staging-hz499`** (lo identifica también el archivo `/z4/staging/docker-compose.staging.yml`).

Además existe `z4-drive.sh`, que solo sube a Drive lo que se le indique, reutilizando la subida de `z4-evidencias.sh` (19-nov-2026).

**Ojo:** el dominio no cambia. Desde este servidor, y desde sus contenedores, `prnoticias.com` apunta a **PRODUCCIÓN**. Las capturas y PageSpeed miden producción, y eso es aceptado.

## Documentos del cliente (prnoticias.com)
- Historial: «Historial web PR parte 2», https://docs.google.com/document/d/1uD6BcJF0Yk4E7A6LxIo-hlcr4ufPfq0VwZEr4zHMXuQ (entradas por técnico; lo de Claude va bajo «Carlos»).
- Ficha técnica: «Ficha y antes de actualizar», https://docs.google.com/document/d/1a3Rqp44obFhFRw1PsjxYMiWDIlBhctUtidgDpwk1Sm4 (los hardcodeos van en Intervención → Harcodeos).

## Archivos
| Ruta | Qué es | ¿Se puede tocar? |
|---|---|---|
| `/z4/web/maintenance/auto-maint.sh` | Script **original**, la referencia de cómo deben funcionar las cosas | **NO** |
| `/z4/web/maintenance/z4-evidencias.sh` | Script nuevo (v10) | Solo con aprobación |
| `/z4/web/maintenance/z4-drive.sh` | Sube archivos o carpetas a Drive, tal cual o en `.tar.gz` (`--help`) | Solo con aprobación |
| `/z4/web/maintenance/testweb/screenshots.js` | Capturador Puppeteer (ya modificado; el original está en `screenshots.js.bak`, si existe) | Solo con aprobación |
| `/z4/web/maintenance/testweb/compare.js` | Comparador (modificado; el original está en `compare.js.bak`) | Solo con aprobación |
| `/z4/web/maintenance/testweb/screenshots_urls.json`, `package.json`, `package-lock.json` | Lista de URLs y dependencias | **NO** |
| `/z4/web/maintenance/testweb/screenshots/{antes,despues}/{capturas,velocidad}/`, `diff/` | Salida del script | Las borra el propio script |
| `/z4/web/maintenance/rclone/rclone.conf` | Credenciales de Drive (remoto `z4maint:`) | **NO. No mostrar nunca su contenido** |
| `/z4/web/config/.env` | Configuración de la web | **NO.** Para leer una variable: `grep '^Z4_DOMAIN=' …` |

## Reglas obligatorias
1. **Cambios mínimos.** No cambies ningún comportamiento sin aprobación explícita del usuario. Antes de editar: explica qué cambias y por qué, enseña el diff y espera el "sí". Numera los cambios; el último aprobado es el 20, más los cambios A–G. Commits en `/z4/web` (rama `prnoticias.com`): `6ad86a5`, `7b96164`, `1ed0634`, `90a4cd4` (prompt), `ebad449` (19), `9f24bf6` (20).
   - `z4-drive.sh` (sin numerar): `74f268e`, `f8a1ee8`, `f40fe9b`, `456a937`, `55e95d9`, `0796ca2`, `8494762` (registro de las 19 pruebas).
   - Este CLAUDE.md y la memoria (`~/.claude/projects/-z4/memory/`) se respaldan en `claude-config` (`staging-hz499/z4/`) con `sync.sh`: sección P del CLAUDE.md global. Ya no se hacen copias `-bck-`.
2. **El original es la referencia.** Si algo funcionaba en `auto-maint.sh`, no se rompe. Ante la duda, compara con el original y dilo. No "mejores" nada que no se haya pedido; proponlo y espera.
3. **Honestidad.** Distingue lo comprobado de lo deducido. Verifica en el servidor con comandos de solo lectura antes de proponer una solución. Si una hipótesis falla, dilo claramente.
4. **Orden de pruebas, de menos a más riesgo:** `bash -n` / `node --check` → comandos de solo lectura → ejecución real.
5. **Pide permiso antes de ejecutar:**
   - `z4-evidencias.sh --capturas`: crea un usuario en WordPress y en producción puede desactivar el 2FA.
   - `auto-maint.sh`.
   - Cualquier `wp` que escriba.
   - `docker-compose`, `rsync`, `apt`, reinicios.
   - `chown`/`chmod` fuera de `testweb/`.
   - `rm -rf` fuera de `testweb/screenshots/`.
6. **Secretos:** no imprimas `rclone.conf`, el `.env` completo ni la clave de PageSpeed.
7. **Versiones siempre fijas** en imágenes y dependencias. Nunca `latest`.
8. Respuestas en español, directas, con los comandos listos para copiar.
9. **Guardar el estado:** sección P del CLAUDE.md global. Aquí van el Estado, los Hechos comprobados y los Pendientes de este proyecto.

## Hechos ya comprobados (no hay que volver a descubrirlos)
- **El script se ejecuta con `sudo`**, igual que el original. Sin root falla el montaje de Drive (`/z4/remote/maint/mount` es de `root:root`) y también `umount`.
- **Imágenes Docker:** `node:16.16.0-alpine3.15` (trae Chromium 99) y `rclone/rclone:1.58.1`. Puppeteer es la 15.5.0 (versión del lock).
  - `node:22.16.0-alpine3.21` (Chromium 136) **no funciona** con Puppeteer 15: falla con `Target.setAutoAttach: Target closed`.
  - Actualizar Node exige actualizar también Puppeteer y el lock, y es una tarea aparte.
- **npm 8 (Node 16)** ejecuta `npm run` con el **UID del propietario de `testweb/`**, aunque el contenedor corra como root. Por eso `testweb/` debe pertenecer a quien lanza el script (cambio 1).
- **Usa `npm install`, no `npm ci`:** `npm ci` borra `node_modules` y vuelve a descargar el Chromium de Puppeteer en cada ejecución.
- **`docker run` debe llevar `-it`:** con solo `-i`, Ctrl-C no detiene el contenedor.
- **WP-CLI** `wp user get … --fields=roles --format=json` devuelve los roles como **texto** (`"editor"` o `"editor, author"`), no como lista.
- **En staging, el login de admin siempre falla.** El usuario temporal se crea en el WordPress de staging, pero el navegador va a producción. Es lo esperado y queda anotado en `errores-manual.txt`.
  - Riesgo: cada intento es un login fallido contra producción. Solid Security podría bloquear la IP del staging. No lances `--capturas` en bucle.
- **2FA:** el protocolo de staging lo deja desactivado, así que aquí el script no lo toca. En producción lo desactiva para todo el sitio y lo reactiva después; esa reactivación está garantizada por `trap`, por una verificación con 3 reintentos y por un tiempo máximo del navegador de 1200 s.
- **`compare.js`:** si antes y después tienen distinta altura, falla con "Image sizes do not match" y aun así termina con código 0. En julio de 2025 se quedaron sin comparar 8 de 16 capturas. Está apuntado como mejora pendiente.
- **`rclone_log.txt`** tiene errores antiguos ("Shared drive not found"), pero la subida del 17-nov a las 15:00 funcionó.
- **Enlace de Drive:** `rclone lsjson --stat z4maint:<dominio>/<fecha>` trata esa carpeta como raíz y **no devuelve ID**. Para obtenerlo hay que listar la carpeta padre: `lsjson --dirs-only z4maint:<dominio>` y coger la entrada cuyo `Name` es la fecha (cambio 16).
- **Lazy load (WP Rocket):** `fullPage` no hace scroll, así que las imágenes fuera de la primera pantalla salían vacías. Esperar más no sirve: hay que recorrer la página antes de capturar (cambio 13).
- **Cookies en prnoticias:** el plugin actual usa `button.wcc-btn-accept[data-tag="accept-button"]`. El selector antiguo, `#wt-cli-accept-btn`, ya no existe como botón, pero se mantiene para otras webs (cambio 14). El navegador comparte cookies entre pestañas: para capturar el banner hace falta un contexto de incógnito.
- **PageSpeed (web):** con el user-agent "HeadlessChrome", Google responde **429 "Sorry..."** al lanzar un análisis, y la web lo muestra como *"Unable to resolve"*. Con el user-agent normal funciona. El formato actual de la URL es `https://pagespeed.web.dev/analysis?url=<url codificada>&form_factor=mobile`, que redirige a `/analysis/<web>/<id>`; cambiando `form_factor=desktop` se ve el mismo informe en escritorio (cambio 15). La API sin clave tiene la cuota diaria agotada; la que usamos lleva clave.
- **PageSpeed (web), informe listo:** los gauges existen en el HTML con ancho 0 mientras sigue analizando, y el de escritorio llega antes. Hay que esperar al gauge "Performance" pintado (ancho > 0) y sin barra de carga visible (cambio 20).
- **Pingdom:** no bloquea el navegador automatizado. La ubicación por defecto cambia entre cargas, así que hay que elegir Germany en `app-select` (`div.option`) y verificarlo. El resultado sale en unos 15 s (cambio 19).
- **Timeout de navegación:** algunas páginas de producción tardan más de 30 s (`categoria-marketing` el 17-nov). El límite de 30 s es el que Puppeteer trae por defecto; no está cambiado.
- **Claude tiene `sudo` sin contraseña en staging** desde el 30-nov (`/etc/sudoers.d/z4-akuario-nopasswd`; detalle en «Agentes IA» → Historial, 30-nov). Las acciones de la regla 5 siguen pidiendo OK antes de ejecutarse.
- **Yago en staging-hz499 (3-dic):** sin usuario, sin grupos y sin su huella en ningún `authorized_keys`. Existe `macconian` (Maka/Daniel, UID 1001); último acceso el 15-abr-2026. **Acceso eliminado el 3-dic** (decisión de Carlos): `usermod -L -e 1`, fuera de `sudo` y `docker` (sigue en `www-data`), `authorized_keys` vacío (su clave era `SHA256:mMJI4jQn…`). Copia en `/root/z4-baja-macconian-20261203/`. Para deshacer: `usermod -U -e '' macconian`, `gpasswd -a macconian sudo`, `gpasswd -a macconian docker` y volver a copiar `authorized_keys`. Su home sigue ahí (incluye un `id_rsa`). Ojo: un glob `/home/*/.ssh/…` sin root no ve los home cerrados (`drwxr-x---`); buscar con `sudo find / -xdev -name 'authorized_keys*'`.
- **Los binlogs solo se purgan al rotar o al arrancar MySQL:** con 30 días de retención seguían ahí los de sep-oct porque `binlog.000013` estaba abierto desde el 4-oct sin llegar a 1G.
- **Limpieza de disco (3-dic):** de 107G (69 %) a 33G (22 %). Borrados: imágenes Docker sin etiqueta y caché de build, `node:22`, `golang:latest`, `mysql:8.4.0`, `mysql:8.4.0-oraclelinux8`, `php:7.3` y `redis:alpine`, los contenedores parados `hardcore_hypatia` y `strange_chebyshev`, el journal (hasta 500M), los binlogs anteriores a `binlog.000013`, 3 dumps del 8-abr en `/home/macconian/go-search-replace-docker`, `/home/akuario/web-20260922-194440.tgz` y `uploads-2026-09.tar.gz`, `/z4/web.backup` y `/z4/web.backup2`. Después, con la baja de Maka, también `vip-cli`, `go-search-replace` y `/home/macconian/go-search-replace-docker`: 32G (21 %). Se dejaron `z4proftest-*`, `redis:5.0.1` (lo usa `config/redis/Dockerfile`) y las imágenes de `z4-evidencias.sh`.
- **Drive:** `z4maint:` es la unidad compartida **«Mantenimientos»** (`team_drive` en `rclone.conf`; `root_folder_id` vacío). `rclone backend drives z4maint:` devuelve su nombre.
- **rclone 1.58.1 no da el nombre de una carpeta a partir de su ID:** `lsjson --stat` devuelve `Name` vacío y no existe `backend query`. Listar toda la unidad (`lsjson -R --dirs-only`) tarda unos 5 s con 500 carpetas; se descartó.
- **`--drive-root-folder-id ID`** al montar hace que esa carpeta sea la raíz. Funciona dentro de «Mantenimientos» y fuera, si la carpeta está compartida con la cuenta de servicio (prueba 19, 19-nov).
- **Zip en el montaje de rclone (sin caché):** no se puede escribir directamente (deducido, sin probar); necesitaría un temporal local. Por eso `z4-drive.sh` solo tiene `--tar`. `zip` no está instalado.
- **`read -p`** no muestra la pregunta si la entrada no viene de una terminal; con `echo |` o `< /dev/null`, `z4-drive.sh` cancela con código 1.
- **Correo del stack:** `send-email.sh` (backups) y `check-certs.sh` (certificados) envían con `openssl s_client -starttls smtp` a `ssl0.ovh.net:587` y no leen las respuestas SMTP: un fallo pasa desapercibido. Para probar una credencial sin enviar nada: `curl --ssl-reqd -K - -X NOOP smtp://ssl0.ovh.net:587` (250 = correcta, 535 / exit 67 = rechazada). En `origin/master` existe `scripts/check-disk-space.sh` (aviso por bytes libres, sin uso). Ojo: la rama `master` **local** está desactualizada (sigue con `no-reply@`); comparar siempre con `origin/master`.
  - Ese envío a ciegas no muestra si llega: `s_client` cierra al acabarse la entrada, antes de las respuestas tras el login, y sale con 0. Con `servidor@` sí llega (prueba a tech@ desde staging, 26-nov, confirmada por Carlos).
  - Sin `-quiet`, `s_client` interpreta `Q` (cerrar) y `R` (renegociar) al principio de un bloque de entrada; `k`/`K` solo con TLS 1.3, y OVH negocia TLS 1.2. El cuerpo de los avisos de backups lleva hasta 1000 líneas de log: riesgo bajo.
  - Contenedores en prod: `backups` (cron generado por `docker-entrypoint.sh` desde los `Z4_BCK_*_CRON` del `.env`; keepalive el día 1 a las 03:00, sin log), `certs` (`check-certs.sh` a las 08:00, avisa con 10 días o menos) y `cron`. En staging no corren.
  - `check-certs.sh` se monta en `certs` como **archivo suelto**: tras un `git pull` el contenedor sigue viendo el archivo viejo hasta `docker restart certs` (comprobado con un contenedor de prueba). `backups` monta `/z4/web` entero y no tiene ese problema.
  - `shellcheck` marca como error la línea `let DIFF_DAYS=(…)` de `check-certs.sh`, pero bash la ejecuta bien (comprobado).
  - Compose (v2.30.2 en staging, v2.27.0 en prod) lee bien los comentarios en línea del `.env` (`VAR="valor" # comentario`); comprobado en staging con un `.env` de prueba.
  - El shell de `akuario` tiene `COMPOSE_FILE` definido: `docker compose config` sin `-f` carga la config real (con secretos).
  - **Staging no deja salir correo desde los contenedores** (a propósito): las reglas `DOCKER-USER` de `/etc/ufw/after.rules` solo dejan conexiones TCP nuevas a 80 y 443 desde `br+`/`docker0` hacia `ens3`; el resto, `REJECT` (tcp-reset). Desde el host sí sale. Documentado en el doc del servidor de staging (https://docs.google.com/document/d/1vUOxaM31luQRZmC9eXhtAg7JsOFPkOkkH9m5RfZCI6U, «UFW e iptables»). En prod, `backups` y `certs` sí llegan a `ssl0.ovh.net:587` (26-nov).

## Producción y mantenimiento con swap (hechos comprobados)
- `rsync_z4web` excluye `data/binlog.*`, `logs/`, `cache/`, `wp-content/cache/`, `uploads/` (van con `cp -al`), `updraft/`, `maintenance/backups/` y los backups de iThemes. Tras el swap, eso solo existe en `/z4/web.original`: al borrarla se pierde (24-nov se perdieron así los backups locales y los binlogs).
- Los enlaces duros (`cp -al`) no ocupan espacio extra, y borrar uno no libera nada mientras quede otro.
- MySQL 8.0.29 tiene los binlogs activos (valor por defecto): ficheros de 1 GB y 30 días de retención, porque `binlog_expire_logs_seconds` está comentado en `config/mysql/conf.d/z4stack-mysql.cnf`. Comprobado en prod el 24-nov (`1 2592000 1073741824`). En staging el formato es ROW con imagen FULL y no hay réplicas.
- La imagen `mysql:8.0.29` no trae `mysqlbinlog`. Para saber qué tabla genera el binlog, con el fichero `F` (p. ej. `binlog.000473`):
  `sudo docker exec db sh -c 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" -NBe "SHOW BINLOG EVENTS IN \"'$F'\""' 2>/dev/null | awk -F'\t' '$3=="Table_map"{t=$6; sub(/.*\(/,"",t); sub(/\).*/,"",t)} {b[t]+=$5-$2} END{for(k in b) printf "%8.1f MB %s\n", b[k]/1048576, k}' | sort -rn | head -12`
  Probado en staging: 9 s con 672 MB.
- Con el disco lleno, MySQL no puede escribir temporales («table … is full», ERROR 1114): las transacciones se quedan abiertas, hay `Lock wait timeout` (en `user_hit_count` de ManageWP y en las metas de visitas), la CPU está casi a 0 y la web cae (24-nov). MySQL no usa el 5 % reservado de ext4.
- Redis en prod: contenedor `ocache`, `redis:7.4.11-alpine`, con `--save "" --appendonly no --maxmemory 4gb --maxmemory-policy allkeys-lru`; solo prefijo `wp`. Drop-in en `httpdocs/wp-content/object-cache.php`.
- Redis Object Cache, según sus desarrolladores: WordPress invalida solo y vaciar la caché al publicar está desaconsejado. Si solo se arregla vaciándola, el tema o un plugin es incompatible, y se mete su grupo en `WP_REDIS_IGNORED_GROUPS`. Último recurso: vaciado horario por WP-Cron. En staging la cadena es WP Rocket + Cloudflare (mu-plugin `z4-cf-bucket-tablet.php`) + Redis; `jnews-view-counter` usa el grupo `jnews-view-counter`.

## Estado (27-nov-2026)
El historial detallado (del 17 al 26-nov) y la tabla de cambios 1–20 y A–G están en la memoria, en `historial-estado-z4.md`. Léelo solo cuando la tarea toque esos temas.

### Prod PR (`hz492`)
- **Redis desactivado** (`wp redis disable`; drop-in sin instalar; `ocache` sigue en marcha). Con Redis, las noticias nuevas no aparecían. La causa está sin encontrar. El mu-plugin que vacía la caché al publicar está descartado (no se quieren parches).
- **Elementor y binlogs, cerrado (24-nov):** el mu-plugin `z4-elementor-popup-cache-nowrite.php` impide reescribir `elementor_atomic_cache_validity__popup-trigger-styles-related-posts`, y la opción está borrada. El binlog crece ~1,4 MB/min.
  - Retención: `SET PERSIST binlog_expire_logs_seconds=604800` (7 días). Está en `/z4/web/data/mysqld-auto.cnf`, que manda sobre `z4stack-mysql.cnf`. Para deshacerlo: `RESET PERSIST binlog_expire_logs_seconds`.
  - Los 131 binlogs de antes del arreglo se purgan solos hacia el 1-2 dic.
  - En cada mantenimiento hay que revisar los bugs elementor#37781, #37016 y #35268 (lo dice la ficha).
  - Para identificar opciones así: tamaño de los eventos `Update_rows` de `wp_options` + las opciones más grandes medidas dos veces, con 60 s entre una y otra.

### Pendientes
- **iosxtreme-hz472** (30-nov): disco lleno por binlogs (el `.cnf` de MySQL no tenía permiso de lectura) y logs sin rotar. Arreglado y documentado en su historial ([Red de foros y blogs de tecnología](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit?tab=t.0#heading=h.ywssb6q7bv16), entrada del 30-nov). Queda, cuando tenga Claude: alerta de disco (`z4-alerta-disco.sh`), investigar los contenedores `great_ritchie` y `distracted_cray` (14 meses en marcha) y comprobar que logrotate ha rotado (`grep z4/web /var/lib/logrotate/status`) y que `binlog.000143` se ha borrado solo hacia el 3-dic.
- **Alta de foros-hz470** (30-nov): APT reparado; arranca con el kernel 164 (el 157 se guarda como vuelta atrás: nada de `autoremove`). VM 111 en `hz447` con `cpu: host` (antes `kvm64`, sin SSE4.2), anotado en el doc de hz447 (https://docs.google.com/document/d/1LAuahHyA539skkTnc79-yxchtBoXYuJf8kkdOixrJDM), con una sección nueva sobre cómo hacerlo. **Alta terminada el 30-nov**: Claude Code con servicio `claude-rc` permanente y modo auto (decisión de Carlos, de momento); documentado en el historial de foros, en hz447 y en «Agentes IA» (entrada del 30-nov). La recuperación de los foros la lleva el Claude de foros-hz470, que además trabaja por SSH en resources-hz458 y z4studios-com-hz455; sus pendientes están en `/home/docker/.claude/pendientes.md` (de foros-hz470). Lo de alinearlo con la política de prod de la fase 2 queda superado (pendiente «Seguridad de Claude en varios servidores»). Queda: cuando exista el servidor dedicado, migrar y fusionar los dos Claude (staging y foros): instrucciones, memoria y pendientes.
- **hz447 (Proxmox 7.2, sin soporte):** actualizarlo más adelante, con cuidado, sin suscripción de pago y cuando haya un Claude en el host. La nota «NO actualizar» de su doc es para evitar actualizaciones por descuido.
- **Aviso por correo de cada entrada SSH** (1-dic, aparcado por Carlos hasta tener mejor organizados el stack, los servidores, el despliegue y git). Decidido: en todos los servidores con z4stack, a tech@ y de todas las entradas, también las de Carlos. Diseño: `pam_exec` (`session optional pam_exec.so quiet /z4/web/scripts/z4-aviso-ssh.sh` al final de `/etc/pam.d/sshd`) y un script que envía como `z4-alerta-disco.sh`, con la misma credencial. El correo lleva usuario, IP y la huella de la clave, sacada del journal. Borrador validado (`bash -n` y shellcheck) en `/z4/claude/z4-aviso-ssh.sh.borrador`, sin instalar. La instalación iría en `deploy/z4-server-init.sh`, que solo se ejecuta en servidores nuevos; en los que ya existen, a mano. Antes de seguir hay que resolver:
  - Cómo llega un cambio a todos los sitios (¿`master` y luego merge en cada rama de sitio?). `z4-alerta-disco.sh` (`205551e`) solo está en la rama `prnoticias.com`, y su cron y su credencial se instalaron a mano.
  - `git fetch` desde staging falla (`Host key verification failed.`): el `origin/master` local (`5092e3a`) puede estar desactualizado.
  - Seguridad: PAM y el cron ejecutan como root scripts de `/z4/web/scripts` (carpeta `UNKNOWN:sudo 775`, script de disco `akuario:akuario`). Hay que comprobar si el contenedor `backups`, que monta `/z4/web`, puede escribir ahí, porque daría root en el host.
  - Pruebas: 1) a mano con `PAM_*` falsas; 2) línea de PAM con una sesión abierta y un SSH nuevo. Para deshacerlo: `sudo sed -i '\#z4-aviso-ssh.sh#d' /etc/pam.d/sshd`.
- **Seguridad de Claude en varios servidores** (27-nov; replanteado el 5-dic): el plan inicial está en el doc «Agentes IA» → Historial, entrada del 27-nov. Fase 1 hecha el 30-nov (entrada del 30-nov). La Fase 2 (repo partido, PR, GitHub Pro) está **descartada**. Nuevo enfoque: un VPS dedicado solo a Claude (OVH VPS-2, Ubuntu 26.04 LTS) que entra por SSH en el resto. El control va en el destino: usuario sin privilegios, `command=` de solo lectura, `from=` y `expiry-time=` en `authorized_keys`. Edición remota: `sshfs` en staging, copiar-editar-devolver en prod y git para el código. Claude Desktop SSH descartado (instala el motor y la credencial en el destino). Siguiente: Carlos contrata el VPS y pasa su nombre clave y su hostname (recordárselo); después, plan detallado de la fase 1 (VPS + staging, con la prueba de `sshfs`). Al final, y solo con el sistema nuevo funcionando: revocar el token clásico de `~/.git-credentials` (solo lo usa `/z4/staging`), explicándole antes a Carlos con detalle qué hace. Alias SSH de Carlos: `z4-staging-prnoticias2024-hz499`, `z4-foros-hz470`, `pr-prnoticias-hz492`.
- **Alerta de disco** (`z4-alerta-disco.sh`, umbral por defecto 75 %, primer argumento `${1:-75}`): funciona en staging (prueba cerrada el 26-nov) y en prod (cerrada el 27-nov). Archivos: credencial en `/etc/z4/alertas-smtp.conf`, cron en `/etc/cron.d/z4-alerta-disco`, log en `/var/log/z4-alerta-disco.log`, estado en `/var/lib/z4-alerta-disco`.
  - **Prod:** con umbral 1 en el cron avisó a las 22:00, 04:15, 10:30 y 16:45 (26-27-nov) y llegaron todos los correos. Desde el 27-nov el cron lleva `z4-alerta-disco.sh 50` (umbral 50 %, decisión de Carlos: disco estable al 38 %, `/dev/md3` de 878G). Script con sha256 `e7ac253d…` igual que staging. Anotado (sugerencias) en la documentación de uso, la ficha de PR y z4stack → Historial.
  - Si el disco baja del umbral, el script borra solo el estado (no hace falta `rm`). Solo escribe en el log cuando avisa o falla.
  - Siguiente: fase 2 (valorar healthchecks.io) y fase 3 (Telegram).
  - Documentación de uso: https://docs.google.com/document/d/1-QoYI1P1aXvNQfysgoWO1KSW3AVZL59vaMI9WypbHY4. Registro en z4stack → Historial.
- **Avisos de backups y certificados** (en prod desde el 26-nov; commits `2fdaddf` y `9baadf4`).
  - Queda comprobar el siguiente backup con el `do-backup.sh` nuevo (lo mira Carlos el 27-nov): `grep -cF -- '-p***'` > 0, `grep -cE -- '-u root -p[^*]|pass:[^*]'` en 0 y dump nuevo en Drive.
  - Queda que llegue el keepalive automático del **1-dic a las 03:00**.
  - Para deshacer: `git reset --keep b46e931` + `docker restart certs`. Lo que queda sin arreglar está en el historial.
- En prod, `git status` muestra `D config/redis/Dockerfile` y `D config/redis/redis.conf` (borrados sin commit). Sin investigar.
- Decidir si se rotan las credenciales de correo que hay en git (`z4stackweb`): `send-email.sh`, `check-certs.sh`, `scripts/check-disk-space.sh` (master) y `deploy/z4-wp-init.sh:151`. Afecta a todos los servidores del stack.
- Decidir si se cambian la contraseña root de MySQL de prod y la de cifrado de los dumps (salieron en el chat del 26-nov). Si se cambia la de cifrado, hay que guardar la anterior para abrir los dumps antiguos.
- **Prod (hz492):** decidir si se borran `/z4/web.backup-eliminarmastarde` y `/z4/web.backup2` (16G cada una). Las de staging se borraron el 3-dic.
- Redis: reproducir el fallo en staging (pide OK: `wp` que escribe). Faltan dos datos: qué bloque o página salía sin actualizar, y si las noticias eran programadas o manuales.
- Protocolo (como sugerencias): comprobar `df` antes de la copia inicial y añadir un paso para lo excluido antes de borrar la original.
- Bots (SQLi en `?amp=`, paginación profunda) → bloquear en Cloudflare. `user_hit_count` (ManageWP) y `_eael_post_view_count` escriben en cada visita.

### `z4-evidencias.sh` y `z4-drive.sh`
- v11 (cambios 1–20 y A–G) probada en las dos fases y con commit. Para comparar, el técnico pasa los tar a una IA con `/z4/web/maintenance/prompt-comparacion-ia.md`.
- `z4-drive.sh` está probado (19 de 19). Documentación: https://claude.ai/artifact/WAAYDQeK1ysT5PMCmDMCMU.
- Las decisiones del 18-nov (Chromium con `apk`, credenciales de Drive en git, los `.bak*` se dejan) y la lista de mejoras (no hacerlas sin que se pidan) están en el historial.
- Pendiente de decisión: H (que el script se relance solo con `sudo` si no es root) y quitar los cambios 2, 5, 6 y 10. Los cambios 21-23 están aprobados para después del mantenimiento (memoria).
- Pendiente: borrar de Drive lo subido en las pruebas de `z4-drive.sh` y `rm -rf /tmp/z4p`; revisar si `akuario` necesita el grupo `docker`.
