# CLAUDE.md — Foros phpBB (foros-hz470, PRODUCCIÓN)

## Qué es esto
Servidor **`foros-hz470`** (hostname `z4-foros-hz470`): VM 111 de Proxmox en el host **`hz447`** (Proxmox 7.2). **Producción.** Aloja 8 foros phpBB 3.0.12 en Docker bajo `/home/docker`, detrás de `nginx-proxy`. Más adelante se migrarán a wpForo (WordPress), conservando las URLs por SEO.

| Foro | Carpeta | Base de datos | Usuario BD |
|---|---|---|---|
| androidforos | `androidforos.es` | `androidforos_DB` | `afsql` |
| foroipod | `foroipod.com` | `foroipod_DB` | `fisql` |
| ipadforos | `ipadforos.com` | `ipadforos_DB` | `ipf2010` |
| ps4foros | `ps4foros.com` | `ps4foros_DB` | `ps4sql` |
| smarttvforos | `smarttvforos.com` | `smarttvforos_DB` | `stfsql` |
| tizenforos | `tizenforos.es` | `tizenforos_DB` | `tfsql` |
| windowsforos | `windowsforos.com` | `windowsforos_DB` | `wfsql` |
| xboxoneforos | `xboxoneforos.com` | `xboxoneforos_DB` | `xofsql` |

Contenedores: `<foro>-web-1` y `<foro>-mysql-1` (proyecto compose = `<foro>`).

## Documentos
- Historial de los foros: [Red de foros y blogs de tecnología](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g) (entrada «26-30 nov 2026»).
- Host: [HZ447 - Hypervisor 001](https://docs.google.com/document/d/1LAuahHyA539skkTnc79-yxchtBoXYuJf8kkdOixrJDM) (cambio de CPU de la VM 111 a `host`, 30-nov).
- Ficha técnica: el mismo documento (Carlos, 30-nov).

## Archivos
| Ruta | Qué es | ¿Se puede tocar? |
|---|---|---|
| `/home/docker/<dominio>/httpdocs/` | Código phpBB 3.0.12 con modificaciones propias («COOKCODE»). Montado en `/var/www/html` del contenedor web. Tiene `.git` | **NO** sin OK |
| `/home/docker/<dominio>/httpdocs/config.php` | Credenciales de la BD | **NO. No mostrar nunca** |
| `/home/docker/<dominio>/httpdocs/cache/` | Caché de phpBB (`sql_*.php`, `data_*.php`, `tpl_*.php`). Millones de ficheros | Borrar solo con OK y con el web parado |
| `/home/docker/<dominio>/httpdocs/logs/users_generator.log` | Log del generador de usuarios (crece en cada visita) | Solo con OK |
| `/home/docker/<dominio>/data/` | Datadir de MariaDB (propietario `lxd` = UID 999). `akuario` no lo puede leer entero: `du` sin `sudo` da cifras falsas | **NO** (solo `sudo ls`/`du`) |
| `/home/docker/<dominio>/<foro>/docker-compose.yml`, `Dockerfile` | Definición de los dos contenedores. Contraseñas en claro | **NO**. Para leerlo, enmascarar `PASSWORD` |
| `/home/docker/nginx-proxy/docker-compose.yml` | `jwilder/nginx-proxy` sin tag, `restart: always`, monta `docker.sock` | **NO** |
| `/home/nginx/certs/`, `/home/nginx/*.key` | Certificados y claves privadas | **NO. No mostrar** |
| `/home/nginx/conf.d/` | Config generada por docker-gen + 47.445 temporales vacíos `docker-gen*` | Solo con OK |
| `/z4/id_rsa` | Clave privada, `root:root` 644 (legible por todos) | **NO. No mostrar nunca** |
| `/home/docker/CLAUDE.md`, `/home/docker/.claude/` | Este archivo y la config de Claude del proyecto (creados por Carlos con `sudo install`) | Sí (sección P del global) |

## Reglas obligatorias
1. **Producción.** Nada que cambie algo sin el OK de Carlos (sección D del global). Plan → OK → un paso → verificar.
2. **`sudo`:** `akuario` no tiene `sudo` sin contraseña. Cualquier comando con `sudo` se le pide a Carlos con el comando exacto, y Claude revisa la salida.
3. **Docker equivale a root** (`akuario` está en el grupo `docker`). Las normas de Claude no son una barrera técnica: son la única barrera.
   - **Sin OK:** `docker ps`, `inspect`, `logs`, `images`, `stats`, y `docker exec` de **solo lectura** (p. ej. un `SELECT`).
   - **Con OK siempre:** `start`, `stop`, `restart`, `rm`, `kill`, `compose` (cualquier subcomando que no sea `config`/`ps`), `build`, `pull`, `network`, `volume`, y cualquier `exec` que escriba (`TRUNCATE`, `UPDATE`, `CHECK/REPAIR TABLE`, `mysqlcheck`, ficheros).
   - **Nunca:** `docker system prune`, `docker volume prune`, `docker image prune`.
   - **Ojo con los `SELECT`:** abrir una tabla MyISAM marcada como rota dispara el auto-repair (`myisam_recover_options=BACKUP`), que escribe y crea un `.BAK` del tamaño de la tabla. En un foro que no está en marcha, solo consultas a tablas concretas (`phpbb_config`) y nunca `information_schema.TABLES`, que abre todas.
4. **MariaDB 5.5 / MyISAM:**
   - `docker stop -t 300` para MySQL (el valor por defecto, 10 s, mata mysqld a medio escribir).
   - Nada de `OPTIMIZE` ni `DELETE` masivos con poco disco (OPTIMIZE copia la tabla entera).
   - No borrar `*.BAK` salvo los de `phpbb_sessions`: uno de otra tabla puede ser la única copia.
   - Contraseña root: `docker exec <foro>-mysql-1 sh -c 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" <foro>_DB -e "…"'` (sin copiarla nunca).
5. **Sistema:**
   - Nada de `reboot`, `qm reboot` ni reinicios de Docker como arreglo.
   - Nada de `apt autoremove`: el kernel 157 se guarda como vuelta atrás del 164 (30-nov).
   - `apt`, `ufw`, cron, permisos y cualquier cambio en `/etc`: con OK.
6. **Millones de ficheros** (`cache/`): `ionice -c3 nice -n19`, `find -maxdepth 1`, nunca `ls` sin filtro ni `rm cache/*`.
7. **Git en `httpdocs`:** los repos son de `www-data` y git se niega («dubious ownership»). Para leer: `git -c safe.directory=<ruta> --no-optional-locks …`. Para escribir (commit, fetch, push): `sg www-data -c "umask 0002; git -c safe.directory=<ruta> …"`, para que lo nuevo en `.git` quede del grupo `www-data` (un `git` normal como `akuario` deja ficheros `akuario:akuario`; arreglo: `sudo chown -R www-data:www-data <ruta>/.git`). El push usa la clave de `akuario` (con frase de paso, la teclea Carlos). No cambiar la config global de git.
10. **Editar PHP en `httpdocs`:** copia en `/home/akuario/backups/`, editar una copia en el scratchpad, `php -l` dentro del contenedor (`docker exec -i <foro>-web-1 php -l < copia`) y `cat copia > destino` (conserva inodo y propietario; Edit y `cp` sobre un fichero nuevo lo dejan de `akuario`). Con el web en marcha, reemplazar un `.php` puede matar procesos de Apache (`Bus error` el 30-nov): mejor con el web parado; si no, con OK.
8. **Secretos:** no imprimir contraseñas de los compose, `config.php`, claves privadas ni `/z4/id_rsa`.
9. **Guardar el estado:** sección P del global. Este CLAUDE.md y la memoria se respaldan en `claude-config` (`foros-hz470/docker/`).

## Hechos ya comprobados (30-nov-2026)
- **Sistema:** Ubuntu 22.04.2, kernel `5.15.0-164` desde el reinicio del 30-nov (instalados también 157 y 163). 4 vCPU, 6,8 GiB de RAM, **sin swap**. `/dev/sda1` ext4 de 117G con **15.482.880 inodos**. SSH en el puerto 22400. Usuarios: `akuario` (1000) y `macconian` (1001, propietario de `/home/docker`).
- **Docker** 23.0.1, Compose v2.16.0, logs `json-file` con rotación 10m×3 (`/etc/docker/daemon.json`). Todos los contenedores, `restart: unless-stopped` (nginx-proxy, `always`): tras un reinicio vuelven a arrancar los que no se pararon con `docker stop`.
- **Web:** `php:5.6.24-apache` + extensión `mysql`. El Dockerfile es idéntico en los 8 foros (windowsforos solo cambia una línea en blanco). Los contenedores van en **UTC**: los logs de phpBB están en UTC.
- **3306 de tizenforos cerrado el 30-nov (22:48):** Carlos quitó `ports:` del compose (copia en `docker-compose.yml.20261130`, junto al original) y se volvió a crear el contenedor con `docker compose up -d --no-deps mysql`. Ahora solo `nginx-proxy` publica puertos (80/443). Antes: `ports: "3306:3306"` en `0.0.0.0`. La VM tiene **IP pública directa** (`188.165.130.82` en `eth1`) y UFW está inactivo: arrancado, MariaDB quedaría expuesto salvo que hz447/OVH lo filtre (sin comprobar). El foro no lo usa (`$dbhost = 'mysql'`, red interna).
- **MyISAM `open` (30-nov):** muchas tablas tenían en la cabecera la marca `open` (no se cerraron bien en caídas anteriores; sin `crashed`). La primera vez que mysqld abre una de ellas con un `SELECT`, `myisam_recover_options` lanza la comprobación automática (en el log, «marked as crashed and should be repaired» → «Checking table»), y si falla, la repara y crea un `.BAK`. `CHECK TABLE` la comprueba **sin** auto-repair y quita la marca. `myisamchk -dv <tabla>.MYI` lee el estado sin abrirla en mysqld. `TRUNCATE` vuelve a crear la tabla desde el `.frm` sin leer los datos: 1 s con 6,7 GB.
- **Inodos, causa del fallo del 27-nov:** el disco se quedó al 100 % de inodos (con 15 GB libres), y eso rompió la instalación del kernel 164 y la de Claude. Carlos borró ~3,1 M de `sql_*.php` de la caché de smarttvforos (con el web parado). El 30-nov a las 17:48: **81 % de inodos (12,39 M) y 26 GB libres (79 %)**.
- **Cachés (tamaño del directorio, que ext4 no reduce al borrar):** androidforos 219 MB, smarttvforos 227 MB (ya vaciada), xboxone 189 MB, ps4 174 MB, foroipod 133 MB, ipad 95 MB, windows 49 MB, **tizenforos 0,1 MB**. Inodos de la carpeta entera de cada foro (27-nov, antes de vaciar smarttv): smarttv 3,1 M, android 3,1 M, xbox 2,7 M, ps4 2,5 M, ipod 1,9 M, ipad 1,6 M, windows 0,27 M, tizen 8 K.
- **androidforos** (el único en marcha) crea **~200 `sql_*.php` por hora** en `cache/`.
- **Cron de phpBB (causa de fondo, 30-nov):** en `includes/functions.php` (`page_footer`) se elige **una** tarea por visita con una cadena `else if`: `queue` → `create_user` (COOKCODE, `modules/users_generator.php`) → `tidy_cache` → `tidy_warnings` → `tidy_database` → `tidy_search` → `tidy_sessions`, y se lanza con un `curl` síncrono a `cron.php`.
  - **No se ejecutaba desde ~mar-2023 en ningún foro:** `phpbb_seo` genera `http://www.<dominio>/cron.php`, Cloudflare responde 301 a https y `curl` no sigue redirecciones; el https falla dentro del contenedor (`errno=60`, CA antiguas). Las fechas `*_last_gc` eran del 16 al 21-mar-2023 (migración a Proxmox); qué cambió entonces, sin verificar. `create_user` ganaba siempre la cadena porque `users_gen_lastcheck` (25-mar-2026, origen desconocido) nunca se actualizaba.
  - **Arreglado en androidforos** (commit `a8853cb9`, rama `androidforos`, publicado): `curl` a `http://127.0.0.1/cron.php` con `Host: <server_name>` (el `.htaccess` redirige cualquier otro Host) y `CURLOPT_TIMEOUT` 10; rama del generador comentada. `get_base_url()` queda sin usar. Copia del original en `/home/akuario/backups/androidforos-functions.php.20261130`.
  - **Los otros 7** tienen las mismas dos líneas (`curl_init(get_base_url() . append_sid…` y `else if (check_if_user_must_be_generated())`). `functions.php` de foroipod y smarttvforos es idéntico al original de androidforos (md5 `8a933774`); windowsforos y xboxoneforos comparten otro (`e73f3976`); ipad, ps4 y tizen, cada uno el suyo.
  - **`phpbb_confirm`:** `session_gc` → `captcha garbage_collect` carga en memoria todos los huérfanos y los borra con un `IN (…)`. Con ~275k agota los 128M de PHP, el proceso muere sin `unlock_cron()` y `cron_lock` bloquea el cron 1 h (pasa cada 24 h). Hay que vaciar `phpbb_confirm` antes de activar el cron.
  - **PHP en los contenedores:** sin `php.ini` (`display_errors=1`, `log_errors=0`, `memory_limit` 128M, `max_execution_time` 30): los errores fatales no quedan en ningún log.
  - androidforos, 30-nov: `phpbb_sessions_keys` tiene 752.347 claves que nada limpia (`max_autologin_time` = 0).
- **MySQL antes del 30-nov:** smarttvforos y windowsforos, «Retry in 60 secs» (disco lleno) desde el 2-ago-2026. ipadforos, «Unknown/unsupported storage engine: InnoDB» desde el 19-sep-2026. El 30-nov arrancan sin errores.
- **`docker logs` falla** en `ipadforos-`, `smarttvforos-` y `windowsforos-mysql-1` («invalid character 'l'…», json del log corrupto). Con `--tail N` sí funciona.
- **Reinicio del 30-nov (~15:30):** los MySQL de android, ipad, smarttv y windows se pararon con «Normal shutdown» y volvieron a arrancar solos. xboxoneforos-mysql se arrancó a las 15:22 y se paró limpio a las 15:30:02.
- **Backups:** no se ve ninguno en el servidor (sin crontab de `akuario`; `/etc/cron.d` solo trae `e2scrub_all`; `/mnt/sdb` vacío, sin montar). `root` y `macconian` tampoco tienen crontab (30-nov). Tampoco rclone ni timers de copia (1-dic). En la unidad compartida «Backups webs» de Drive, de los foros solo hay: `hz401/` (29-ago-2022, tarballs de hz401 antes de la baja; `docker.tgz` de 110 GB, de donde Maka sacó los foros en mar-2023; **sin abrir**, que lleve las 8 BD es deducción) y `tizenforos.es/db.dump-20241202-115851.gz` (114 MB, subido a mano por daniel). Ninguna BD posterior a ago-2022 salvo tizenforos. El sistema de backups de z4stack (contenedor `backups`, rclone + Drive, cuenta `backups-automaticos`, de Maka, may-2022) y Akeeba (webs WordPress, lanzado desde resources) no cubren los foros. Tamaño de las BD (1-dic): ipad 4,2 GB, android 805 MB, ipod 614 MB, windows 274 MB, ps4 202 MB, xbox 196 MB, smarttv 127 MB, tizen 88 MB.
- **Autoría (1-dic, por `git log` y el historial de Drive):** Maka = Daniel Macarrón (usuario `macconian`). Suyos: el volcado de la BD (`c2480137`, 8-oct-2013) y los GIF (`6f8b7977`, 11-oct-2013) de ipadforos, el generador de usuarios (`4df21332`, 16-dic-2013) y la migración a esta VM (17-mar-2023, entrada «Migración a Proxmox 03/2023»). El push de 735 MB que llenó resources lo lanzó Claude el 30-nov sin mirar el espacio del destino.
- **UFW inactivo** (30-nov): solo filtra lo que haya en Proxmox/hz447 (sin comprobar).
- **`unattended-upgrades` está activo.** El kernel 157 está marcado `manual` (`apt-mark`, 30-nov) para que ningún autoremove lo quite. Para deshacerlo: `sudo apt-mark auto linux-image-5.15.0-157-generic linux-modules-5.15.0-157-generic linux-headers-5.15.0-157-generic linux-headers-5.15.0-157`.
- **`/home/nginx/conf.d`:** 47.445 temporales vacíos `docker-gen*` (de `root`, de nov-2023 a ago-2026). Hoy no se crean.
- **ipadforos, historia reescrita (1-dic):** los 313 commits de 2013-2018 que nunca se publicaron se reescribieron con `filter-branch` (en una copia) sin `db/dump.sql.gz` (205 MB, BD de 2013) ni 32 `styles/Macinscott_3/theme/images/menu/animation_*.gif` (524 MB). Push de 11 MB (`96334a5b..39692237`) y `reset --mixed` en producción (antes `590250e2`, sigue en el reflog). El primer intento (735 MB) llenó el disco del servidor git (`resources-hz458`). `styles/Macinscott_3` no existe en disco (906 borrados sin commit): el estilo 3 está activo en la BD, pero `override_user_style` = 1 obliga a todos a usar el 2.
- **Clonar en local un repo de `httpdocs`:** el `-c safe.directory` no llega a `upload-pack`; usar `git clone --no-local --upload-pack="git -c safe.directory=<ruta>/.git upload-pack" <ruta> <destino>`.

## Estado (30-nov-2026, 22:50): los 8 foros online
| Foro | web | mysql | Commit del arreglo |
|---|---|---|---|
| androidforos | Up, cron operativo desde las 20:26 | Up | `a8853cb9` (publicado) |
| smarttvforos | Up desde 21:23 | Up | `f270132b` (publicado) |
| foroipod | Up desde 21:25 | Up | `026526e6` (publicado) |
| windowsforos | Up desde 21:26 | Up | `8bd2ca9c` (publicado) |
| xboxoneforos | Up desde 21:27 | Up | `8e37af60` (publicado) |
| ipadforos | Up desde 21:28 | Up | `39692237` (publicado el 1-dic, historia reescrita) |
| ps4foros | Up desde 21:29 | Up | `d51a55b0` (publicado) |
| tizenforos | Up desde 22:49 | Up desde 22:48 (sin el 3306) | `c73b952f` (publicado) |

Horas locales (los logs de los contenedores van en UTC, una hora menos). En los 7 levantados hoy (tizenforos incluido, 80 tablas OK, `phpbb_sessions` 1,95 M filas): `CHECK TABLE` todo OK, `TRUNCATE` de `phpbb_sessions` y `phpbb_confirm`, las 4 tareas de `cron.php` con 200, `cron_lock` 0, sin errores PHP. Disco al 29 % (84 GB libres), inodos al 6 %, RAM disponible ~4 GB. Scripts, salidas del CHECK y parches: `/home/akuario/levantar-foros-20261130/`. Copias de los `functions.php` originales: `/home/akuario/backups/<foro>-functions.php.20261130`.

## Pendientes (por prioridad)
**Orden acordado con Carlos (1-dic):** 2 (hoy, 20:40) → ~~19~~ (hecho el 1-dic) → 9 (`/z4/id_rsa`) → 7 y 14 (antes de empezar, explicárselos claro, en corto y sin jerga) → 10, 11, 17 y 18 (sobre la marcha) → 12. 5 descartado por ahora y 6 aparcado.

1. **Drive:** las sugerencias del 30-nov y las primeras del 1-dic están **aceptadas**. **Sugerencias nuevas del 1-dic (tarde), pendientes de aceptar:**
   - [Servidor resources](https://docs.google.com/document/d/1PMGr0nY_rJB-Y3w-tWJ6EKcvIpvBUi3L3-UUscSLrqg/edit?tab=t.0): título del H2 → «Disco lleno al publicar ipadforos (735 MB de historia subidos por Maka en 2013)»; en «Qué pasó», que el push lo lanzó Claude sin mirar el espacio y el párrafo «Origen» (commits de Maka); en Matrículas, «backend … la API de matrículas». Al aceptar, refrescar el índice.
   - [Red de foros y blogs](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g): párrafo «Origen del problema» al principio de la entrada «26-30 nov 2026», con Maka como responsable.
   - [HZ447](https://docs.google.com/document/d/1LAuahHyA539skkTnc79-yxchtBoXYuJf8kkdOixrJDM): H2 «01/12/2026 (Carlos) - VM 105 (resources-hz458): disco lleno», con enlace a resources. Refrescar su índice.
   - [Docu antigua HZ401](https://docs.google.com/document/d/1aYqYGWrfoaBFYUBM5BEbp2awxMSy9v6SE5Ow-dX7N3o/edit#heading=h.pv80ktjyplkv): línea «Estado actual…» bajo la entrada 23/08/2022. **Ojo:** aceptar el texto y **rechazar las sugerencias de formato sobre «Mo» de «Movidos»** (el párrafo siguiente): se colaron por un error de posiciones y la API no las puede retirar.
   - [Agentes IA](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4): H2 «1 dic 2026 Carlos - Lección: comprobar el destino antes de un push grande». Refrescar el índice (tampoco lista «Relevo sin preguntas»).
   - **Sugerencias del 1-dic (noche), pendientes de aceptar:** [Servidor resources](https://docs.google.com/document/d/1PMGr0nY_rJB-Y3w-tWJ6EKcvIpvBUi3L3-UUscSLrqg/edit?tab=t.0): H2 «01/12/2026 (Carlos) - Disco del 98 % al 76 %…» arriba del historial y dos retoques en «Qué es este servidor» (Cron de Akeeba, Usuarios). [Agentes IA](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4): H2 «1 dic 2026 Carlos - Acceso de Claude a un servidor sin Claude…». Refrescar el índice de los dos.
   - En el historial de foros quedan 69 sugerencias antiguas de otras personas (Yago, Maka, Alain; 2023-2024), que no son nuestras.
   - Lección de cálculo: las posiciones UTF-16 se calculan con `python3 - <<'EOF'` (heredoc), nunca con `python3 -c "…"`: en esta máquina los acentos de los argumentos cuentan doble (1-dic).
2. ~~Causa de fondo~~ **Arreglada en androidforos el 30-nov** (ver «Cron de phpBB» en Hechos). Comprobación automática programada para el **1-dic a las 20:40** (`trig_01WNFYaGYHMdmgAMPWyPGESK`): que la primera `tidy_sessions` completa termina con `cron_lock` a 0 y borra los intentos de login viejos. Si la sesión no está viva, revisarlo a mano. **Ojo:** ese aviso llega a la sesión anterior (la del 30-nov), no a la nueva. Además, recordatorio en la sesión del 1-dic (tarde) a las 21:00 (`trig_01LJiBj49BwpijDAiPXCJJz1`). Si el 1-dic a las 21:00 Carlos no ha recibido ninguna de las dos notificaciones, hazlo tú: solo lecturas (log de `cron.php` de los últimos 30 min, `cron_lock`, `*_last_gc`, `phpbb_login_attempts` con `attempt_time` de hace más de 6 h, `COUNT(*)` de `phpbb_confirm`, errores `Fatal`/`Bus error`, y que `users_generator.log` no ha crecido desde el 30-nov 19:26:50 UTC). Después, diagnóstico corto.
3. ~~Levantar el resto de foros~~ **Hecho el 30-nov:** 6 entre las 21:23 y las 21:30, y tizenforos a las 22:49, tras cerrar el 3306. Cómo se levantó tizenforos (sirve de receta para un foro ya parcheado): `docker start tizenforos-mysql-1`, `cabeceras.sh` y `check.sh tizenforos`, `TRUNCATE` (en `aplica.sh` ya no vale tal cual porque aborta si el md5 no es el original: hacer solo el `TRUNCATE`), y `arranca.sh tizenforos tizenforos.es`. Procedimiento original, como referencia: por cada foro: con el web parado y el MySQL arrancado, `CHECK TABLE` de las tablas clave, `TRUNCATE phpbb_sessions` y `phpbb_confirm`, parche del cron en su `functions.php` (regla 10) y commit (regla 7); arrancar el web y verificar como en androidforos (`cron.php` con 200, fechas `*_last_gc`, sin 404 ni fatales). xboxoneforos e ipadforos: revisar tablas antes (SIGKILL y fallo de InnoDB).
   - **Relevo del 30-nov:** Carlos dio OK a **empezar por smarttvforos**: su `functions.php` es idéntico al original de androidforos (md5 `8a933774`), así que el parche es `cat` de `/home/docker/androidforos.es/httpdocs/includes/functions.php` (comprobando antes el md5 del original); su MySQL ya está arrancado y su `phpbb_sessions` ocupaba 6,3 GB. Cada paso que cambie algo sigue necesitando su OK (regla 1). Las lecturas, sin preguntar.
   - Orden después: foroipod (mismo fichero que smarttv), windowsforos y xboxoneforos (comparten fichero), y luego ipadforos, ps4foros y tizenforos (parche propio cada uno, mismas dos líneas). Antes de arrancar cada web, comprobar que el `Host` de su `.htaccess` coincide con su `server_name`.
4. ~~Vaciar las cachés `sql_*.php`~~ **Hecho el 30-nov (19:40-19:52) en los 8 foros**, con `/home/akuario/limpia-cache.sh` (solo borra `sql_[0-9a-f]{32}.php` si el web está parado; androidforos se paró y volvió a arrancar, responde 200). Resultado: inodos del 81 % al **6 %**, disco del 79 % al **41 %** (70 GB libres). Logs en `/home/akuario/limpieza-cache-*.log`.
   - Decisión de Carlos (30-nov): **el generador de usuarios falsos (`users_generator`) se desactiva** (hecho en androidforos, documentado).
5. ~~Backups de las BD~~ **Decisión de Carlos (1-dic): no se montan ahora.** Los foros son viejos, hay copia en Drive y el código está en git; los backups se harán con z4stack al migrar a wpForo (pendiente 12). Lo que hay, en Hechos («Backups»): de 7 BD no hay copia posterior a ago-2022.
6. Alerta de disco **y de inodos** (aquí y en resources-hz458). **Aparcado (1-dic):** z4stack ya tiene `scripts/z4-alerta-disco.sh` (doc z4stack, entrada del 24-nov-2026); reutilizarlo cuando haya tiempo.
7. `myisam_recover_options=BACKUP` (los `.BAK` llenan el disco).
8. ~~Cerrar el 3306 de tizenforos~~ **Hecho el 30-nov (22:48)**, ver Hechos. Cómo se hizo: quitar el bloque `ports:` de `/home/docker/tizenforos.es/tizenforos/docker-compose.yml` (el web usa la red interna) y crear el contenedor con `docker compose up -d` desde esa carpeta. **OK de Carlos el 30-nov** (nada externo usa el 3306). El compose es de `macconian:staff` 664 y `akuario` no está en `staff`: lo edita Carlos con `sudo cp -p <compose> <compose>.20261130` y `sudo sed -i '/^    ports:$/{N;/\n    - "3306:3306"$/d}' <compose>` (probado sobre una copia: quita solo las líneas 29-30 y `docker compose config` sigue siendo válido). Después, Claude: `cd /home/docker/tizenforos.es/tizenforos && docker compose up -d --no-deps mysql`, y luego el pendiente 3. Ojo: en esa carpeta hay un fichero de 114 MB con nombre ilegible (`��~`, dic-2024, de `macconian`), sin revisar.
9. `/z4/id_rsa` legible por todos: averiguar de quién es y quitarle permisos.
10. Limpiar los `docker-gen*` de `/home/nginx/conf.d`.
11. Apache con cientos de horas de CPU antes de la parada: vigilar.
12. A medio plazo: migración a wpForo (y salir de MariaDB 5.5 / PHP 5.6).
13. ~~`safe.directory` en `~/.gitconfig`~~ **Quitado por Carlos el 30-nov** (regla 7 vigente).
14. androidforos: `phpbb_sessions_keys` con 752.347 claves de «recordarme» que nada limpia. Decidir si se purgan las antiguas o se pone `max_autologin_time`. smarttvforos también tiene `max_autologin_time` = 0 (en el resto, sin mirar); en ipadforos, `phpbb_sessions_keys` ocupa 579 MB.
15. ~~`z4_limpiarcache.php`~~ **Retirado el 30-nov (~21:55)** por decisión de Carlos: nada del código lo incluía y no había accesos en los logs. Se usaba por consola (NOTA CARLOS del 22-abr-2024 en el historial); alternativa: ACP, «Purgar la caché» (y `tidy_cache` cada 2 h). Copia en `/home/akuario/backups/z4_limpiarcache-20261130/` (700). Documentado en el historial (seguimiento del 30-nov y línea tras la NOTA). Datos de entonces: en la raíz web de 6 foros (android, ipod, ipad, smarttv, windows y xbox; abr-2023, fuera de git; en android es de `www-data`, en el resto de `akuario`; los 6 son idénticos, md5 `1ce29820`): carga `common.php` y hace `$cache->purge()` **sin autenticación**: cualquiera puede vaciar la caché de phpBB desde Internet. Decidir si se borra.
16. ~~Publicar los commits del arreglo~~ **Hecho:** androidforos y 6 más el 30-nov, estos con `/home/akuario/levantar-foros-20261130/push.sh` (windows y tizen pasaron al remoto actual `ssh://git@git.cookinapps.com:22922/git-server/repos/premodforos.git`), e ipadforos el 1-dic con la historia reescrita (ver Hechos). Los 8 foros están al día con su rama remota.
   - androidforos, 30-nov 21:36: `cron_lock` = `1796066812 …` (19:26:52 UTC, la `tidy_sessions` que murió antes del `TRUNCATE` de `phpbb_confirm`). No pasa nada: caducó a las 20:26 UTC y no se ha vuelto a llamar al cron porque no tocaba ninguna tarea. COOKCODE multiplica `session_gc` × 60, así que `tidy_sessions` va **cada 24 h** (la siguiente, el 1-dic a las 19:26 UTC), lo que comprueba el pendiente 2.
17. ps4foros: rastreadores atrapados en URLs relativas encadenadas (`/juegos/reparaciones/info-tutorial/analisis/…`), que dan 404. Ya pasaba antes; prioridad baja (SEO).
18. Revisar `phpbb_tags` en smarttv, windows e ipad: `CHECK TABLE` avisa de una fila con `auto_increment` = 0. Es inocuo; solo para saberlo.
19. ~~`resources-hz458` al 99 %~~ **Hecho el 1-dic (19:15-19:35), con OK de Carlos para hacerlo todo:** disco del 98 % al **76 % (7,2 GB libres)** y RAM disponible de 212 MiB a ~2,9 GiB. Se pararon los 92 `remotecli` colgados (todos de piantao.es, que ya no es cliente; comentado en el cron) y `backup.sh` de `cron-akeeba_2` lleva ahora `timeout -k 60 3h … --init`. Al revisar salió que **`db` (MongoDB de Matrículas), `mongo` (bot) y `nginx-gen` estaban caídos desde el 30-nov 22:46** por el disco lleno que causó nuestro push: arrancados y verificados. Journal limitado a 200 MB, `/etc/logrotate.d/z4-resources`, imágenes y binarios de VS Code sin usar fuera. Detalle y pendientes de allí (2 clientes sin copias de Akeeba, `cron-akeeba` roto, claves de Akeeba, `daemon.json` sin aplicar, `repos.bck`…) en [Servidor resources](https://docs.google.com/document/d/1PMGr0nY_rJB-Y3w-tWJ6EKcvIpvBUi3L3-UUscSLrqg/edit?tab=t.0), entrada «Disco del 98 % al 76 %…». No es de este proyecto: los pendientes de allí viven en ese documento.
   - **Acceso a resources-hz458:** clave `~/.ssh/resources_ed25519` (frase que solo sabe Carlos), restringida a la IP de foros-hz470, sin reenvíos y caduca el **31-dic-2026**. Carlos abre: `ssh -i ~/.ssh/resources_ed25519 -o IdentitiesOnly=yes -o ControlMaster=yes -o ControlPath=~/.ssh/cm-resources -o ControlPersist=3h -p 22400 akuario@188.165.132.133 true`. Claude reutiliza: `ssh -o ControlPath=~/.ssh/cm-resources x '<cmd>'`. Allí `akuario` está en `docker` y en `sudo` (con contraseña); root sin sudo, solo con OK: `docker run --rm --privileged --pid=host --entrypoint nsenter akeeba-cron-2-cron-akeeba -t 1 -m -u -i -n -p -- <cmd>`. Las mismas reglas que aquí (regla 3).
   - **Lección:** al leer `cron.config` de Akeeba, las claves salieron en claro porque van como argumento suelto (ya es regla global, sección I). Cambiarlas está en los pendientes de resources (no prioritario).
