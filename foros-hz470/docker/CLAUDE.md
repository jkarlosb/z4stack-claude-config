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
- **tizenforos publica el 3306** en `0.0.0.0` (`ports: "3306:3306"` en su compose). Ahora no escucha porque está parado.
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
- **Backups:** no se ve ninguno en el servidor (sin crontab de `akuario`; `/etc/cron.d` solo trae `e2scrub_all`; `/mnt/sdb` vacío, sin montar). `root` y `macconian` tampoco tienen crontab (30-nov).
- **UFW inactivo** (30-nov): solo filtra lo que haya en Proxmox/hz447 (sin comprobar).
- **`unattended-upgrades` está activo.** El kernel 157 está marcado `manual` (`apt-mark`, 30-nov) para que ningún autoremove lo quite. Para deshacerlo: `sudo apt-mark auto linux-image-5.15.0-157-generic linux-modules-5.15.0-157-generic linux-headers-5.15.0-157-generic linux-headers-5.15.0-157`.
- **`/home/nginx/conf.d`:** 47.445 temporales vacíos `docker-gen*` (de `root`, de nov-2023 a ago-2026). Hoy no se crean.

## Estado (30-nov-2026, 21:05)
| Foro | web | mysql |
|---|---|---|
| androidforos | Up, **cron operativo** desde las 20:26 (parche + `TRUNCATE` de `phpbb_sessions` y `phpbb_confirm`) | Up |
| ipadforos, smarttvforos, windowsforos | parado | **Up** (arrancaron solos tras el reinicio) |
| xboxoneforos | parado | parado (limpio, 30-nov 15:30) |
| ps4foros, tizenforos, foroipod | parado | parado (limpio, 26-nov) |

Todos los foros salvo androidforos están parados **a propósito**. La causa de fondo ya está arreglada en androidforos; los demás se levantan uno a uno con el pendiente 3. No hay prisa.

## Pendientes (por prioridad)
1. ~~Documentar en Drive~~ **Hecho el 30-nov:** subsección «Seguimiento 30-nov… caché SQL, cron de phpBB y generador de usuarios» en el historial de foros (entrada «26-30 nov 2026») y H3 «Carlos (Claude)» en «Protocolo para levantar foros cuando se caen». Carlos aceptó las sugerencias.
2. ~~Causa de fondo~~ **Arreglada en androidforos el 30-nov** (ver «Cron de phpBB» en Hechos). Comprobación automática programada para el **1-dic a las 20:40** (`trig_01WNFYaGYHMdmgAMPWyPGESK`): que la primera `tidy_sessions` completa termina con `cron_lock` a 0 y borra los intentos de login viejos. Si la sesión no está viva, revisarlo a mano. **Ojo:** ese aviso llega a la sesión anterior (la del 30-nov), no a la nueva. Si el 1-dic a las 21:00 Carlos no ha recibido la notificación, hazlo tú: solo lecturas (log de `cron.php` de los últimos 30 min, `cron_lock`, `*_last_gc`, `phpbb_login_attempts` con `attempt_time` de hace más de 6 h, `COUNT(*)` de `phpbb_confirm`, errores `Fatal`/`Bus error`, y que `users_generator.log` no ha crecido desde el 30-nov 19:26:50 UTC). Después, diagnóstico corto.
3. **Levantar el resto de foros, de uno en uno.** Por cada foro: con el web parado y el MySQL arrancado, `CHECK TABLE` de las tablas clave, `TRUNCATE phpbb_sessions` y `phpbb_confirm`, parche del cron en su `functions.php` (regla 10) y commit (regla 7); arrancar el web y verificar como en androidforos (`cron.php` con 200, fechas `*_last_gc`, sin 404 ni fatales). xboxoneforos e ipadforos: revisar tablas antes (SIGKILL y fallo de InnoDB).
   - **Relevo del 30-nov:** Carlos dio OK a **empezar por smarttvforos**: su `functions.php` es idéntico al original de androidforos (md5 `8a933774`), así que el parche es `cat` de `/home/docker/androidforos.es/httpdocs/includes/functions.php` (comprobando antes el md5 del original); su MySQL ya está arrancado y su `phpbb_sessions` ocupaba 6,3 GB. Cada paso que cambie algo sigue necesitando su OK (regla 1). Las lecturas, sin preguntar.
   - Orden después: foroipod (mismo fichero que smarttv), windowsforos y xboxoneforos (comparten fichero), y luego ipadforos, ps4foros y tizenforos (parche propio cada uno, mismas dos líneas). Antes de arrancar cada web, comprobar que el `Host` de su `.htaccess` coincide con su `server_name`.
4. ~~Vaciar las cachés `sql_*.php`~~ **Hecho el 30-nov (19:40-19:52) en los 8 foros**, con `/home/akuario/limpia-cache.sh` (solo borra `sql_[0-9a-f]{32}.php` si el web está parado; androidforos se paró y volvió a arrancar, responde 200). Resultado: inodos del 81 % al **6 %**, disco del 79 % al **41 %** (70 GB libres). Logs en `/home/akuario/limpieza-cache-*.log`.
   - Decisión de Carlos (30-nov): **el generador de usuarios falsos (`users_generator`) se desactiva** (hecho en androidforos, documentado).
5. Backups de las BD fuera del servidor: verificar si existen.
6. Alerta de disco **y de inodos**.
7. `myisam_recover_options=BACKUP` (los `.BAK` llenan el disco).
8. Cerrar el 3306 de tizenforos.
9. `/z4/id_rsa` legible por todos: averiguar de quién es y quitarle permisos.
10. Limpiar los `docker-gen*` de `/home/nginx/conf.d`.
11. Apache con cientos de horas de CPU antes de la parada: vigilar.
12. A medio plazo: migración a wpForo (y salir de MariaDB 5.5 / PHP 5.6).
13. ~~`safe.directory` en `~/.gitconfig`~~ **Quitado por Carlos el 30-nov** (regla 7 vigente).
14. androidforos: `phpbb_sessions_keys` con 752.347 claves de «recordarme» que nada limpia. Decidir si se purgan las antiguas o se pone `max_autologin_time`.
