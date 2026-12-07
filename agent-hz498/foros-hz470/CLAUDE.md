# CLAUDE.md — Foros phpBB (foros-hz470, PRODUCCIÓN)

> **Desde el 6-dic-2026 Claude trabaja desde agent-hz498**, no en este servidor. Las rutas son de foros-hz470: leer con `ssh foros-hz470` (usuario agent, sin sudo ni docker); administrar con `foros-hz470-admin` (akuario). resources-hz458 y z4studios-com-hz455 tienen su propia carpeta en agent-hz498 desde el 7-dic-2026; aquí queda lo hecho desde foros que les afecta (certificados del 6-dic en Hechos).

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
| `/z4/id_rsa` | Clave privada RSA cifrada, `root:root` 600 desde el 1-dic (antes 644). Ver Hechos | **NO. No mostrar nunca** |
| `/home/docker/.claude/hechos.md`, `pendientes.md` | Hechos comprobados y pendientes del proyecto (se leen bajo demanda; los respalda `sync.sh`) | Sí (sección P del global) |
| `/home/docker/CLAUDE.md`, `/home/docker/.claude/` | Este archivo y la config de Claude del proyecto (creados por Carlos con `sudo install`) | Sí (sección P del global) |

## Reglas obligatorias
1. **Producción.** Nada que cambie algo sin el OK de Carlos (sección D del global). Plan → OK → un paso → verificar.
2. **`sudo`:** `akuario` no tiene `sudo` sin contraseña. Carlos autorizó el 1-dic a usar root a través de Docker: `docker run --rm --pull=never --privileged --pid=host --entrypoint nsenter androidforos-web:latest -t 1 -m -u -i -n -p -- <cmd>` (esa imagen trae `nsenter`; `mariadb:5.5` no). Lecturas como root, sin preguntar; cualquier cambio, con OK (regla 1). **Siempre `--pull=never`:** sin él, una imagen que no está en local se descarga (1-dic: `php:5.6.24-apache` empezó a bajarse y dejó la imagen huérfana `68909872a0b2`, ya borrada).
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
9. **Guardar el estado:** sección P del global. Este CLAUDE.md, `.claude/hechos.md`, `.claude/pendientes.md` y la memoria se respaldan en `claude-config` (`agent-hz498/foros-hz470/`) con `sync.sh` desde agent-hz498.

## Estado (5-dic-2026)
- Los 8 foros en marcha (`docker ps`, 5-dic 20:05: los 17 contenedores «Up 2 days»). PHP 5.6.40 con mitigaciones de PHP2Shell, Docker 29.10.1, kernel 204, origen solo para Cloudflare. Registro cerrado y spam ocultado (3-dic); bots de IA reconocidos.
- **Al empezar una tarea en este servidor, lee `/home/docker/.claude/pendientes.md`** (pendientes abiertos y su orden). Los hechos comprobados (versiones, causas, rutas, accesos, decisiones), en `/home/docker/.claude/hechos.md`, cuando los necesites.
- Al guardar el estado: Estado (aquí, corto), hechos y pendientes, cada uno en su fichero (sección P del global).
