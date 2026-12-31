# CLAUDE.md — Foros phpBB (foros-hz470, PRODUCCIÓN)

> Claude trabaja desde agent-hz498 (desde el 6-dic-2026 ya no está instalado aquí). Las rutas son de foros-hz470. Leer: `ssh foros-hz470` (agent, sin sudo ni docker). Estándar: `ssh foros-hz470-web 'sudo -n …'` (agent-web, certificado corto `web-foros`; solo bajas de usuarios: `z4-foro-lista` lee y `z4-foro-baja` escribe; skill `z4-baja-usuario-foro`). Root: `ssh foros-hz470-root 'sudo -n …'` (agent-root, certificado corto `root-foros` que firma Carlos). Root por docker como akuario (`foros-hz470-admin`): solo como excepción puntual con OK de Carlos. Detalle en `/home/agent/work/CLAUDE.md`.

## Qué es esto
Servidor **`foros-hz470`** (hostname `z4-foros-hz470`): VM 111 de Proxmox en el host **`hz447`**. **Producción.** 8 foros phpBB 3.0.12 en Docker bajo `/home/docker`, detrás de `nginx-proxy`; contenedores `<foro>-web-1` y `<foro>-mysql-1`. Lista de foros, carpetas y bases de datos: `.claude/hechos.md`. Migración a WordPress + wpForo (pendiente 12): poco probable, no son rentables (Carlos, 31-dic-2026).

## Documentos
- Historial y ficha: [Red de foros y blogs de tecnología](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g).
- Host: [HZ447 - Hypervisor 001](https://docs.google.com/document/d/1LAuahHyA539skkTnc79-yxchtBoXYuJf8kkdOixrJDM).

## Archivos
| Ruta | Qué es | ¿Se puede tocar? |
|---|---|---|
| `/home/docker/<dominio>/httpdocs/` | Código phpBB con cambios propios («COOKCODE»), montado en `/var/www/html`; tiene `.git` | **NO** sin OK |
| `/home/docker/<dominio>/httpdocs/config.php` | Credenciales de la BD | **NO. No mostrar nunca** |
| `/home/docker/<dominio>/httpdocs/cache/` | Caché de phpBB, millones de ficheros | Borrar solo con OK y con el web parado |
| `/home/docker/<dominio>/httpdocs/logs/users_generator.log` | Log del generador de usuarios | Solo con OK |
| `/home/docker/<dominio>/data/` | Datadir de MariaDB (UID 999); `du` sin root da cifras falsas | **NO** (solo `ls`/`du` como root) |
| `/home/docker/<dominio>/<foro>/docker-compose.yml`, `Dockerfile` | Los dos contenedores; contraseñas en claro | **NO**. Para leerlo, enmascarar `PASSWORD` |
| `/home/docker/nginx-proxy/docker-compose.yml` | nginx-proxy, monta `docker.sock` | **NO** |
| `/home/nginx/certs/`, `/home/nginx/*.key` | Certificados y claves privadas | **NO. No mostrar** |
| `/home/nginx/conf.d/` | Config de docker-gen + temporales `docker-gen*` | Solo con OK |
| `/z4/id_rsa` | Clave privada RSA cifrada, root 600 (ver hechos) | **NO. No mostrar nunca** |

## Reglas obligatorias
1. **Producción.** Nada que cambie algo sin el OK de Carlos (sección D del global). Plan → OK → un paso → verificar.
2. **Root:** con `agent-root` (arriba). Si hace falta root por docker (excepción con OK): `docker run --rm --pull=never --privileged --pid=host --entrypoint nsenter androidforos-web:latest -t 1 -m -u -i -n -p -- <cmd>` (esa imagen trae `nsenter`; `mariadb:5.5` no). **Siempre `--pull=never`:** sin él, una imagen que no está en local se descarga (1-dic: `php:5.6.24-apache`).
3. **Docker equivale a root.** Las normas de Claude son la única barrera.
   - **Sin OK:** `docker ps`, `inspect`, `logs`, `images`, `stats`, y `docker exec` de **solo lectura** (p. ej. un `SELECT`).
   - **Con OK siempre:** `start`, `stop`, `restart`, `rm`, `kill`, `compose` (salvo `config`/`ps`), `build`, `pull`, `network`, `volume`, y cualquier `exec` que escriba (`TRUNCATE`, `UPDATE`, `CHECK/REPAIR TABLE`, `mysqlcheck`, ficheros).
   - **Nunca:** `docker system prune`, `docker volume prune`, `docker image prune`.
   - **Ojo con los `SELECT`:** abrir una tabla MyISAM marcada como rota dispara el auto-repair (`myisam_recover_options=BACKUP`), que escribe y crea un `.BAK`. En un foro parado, solo tablas concretas (`phpbb_config`) y nunca `information_schema.TABLES`.
4. **MariaDB 5.5 / MyISAM:**
   - `docker stop -t 300` para MySQL (con 10 s mata mysqld a medio escribir).
   - Nada de `OPTIMIZE` ni `DELETE` masivos con poco disco.
   - No borrar `*.BAK` salvo los de `phpbb_sessions`.
   - Contraseña root: `docker exec <foro>-mysql-1 sh -c 'mysql -uroot -p"$MYSQL_ROOT_PASSWORD" <foro>_DB -e "…"'` (sin copiarla nunca).
5. **Sistema:** nada de `reboot`, `qm reboot` ni reinicios de Docker como arreglo; nada de `apt autoremove` (el kernel 157 se guarda como vuelta atrás); `apt`, `ufw`, cron, permisos y cualquier cambio en `/etc`, con OK.
6. **Millones de ficheros** (`cache/`): `ionice -c3 nice -n19`, `find -maxdepth 1`, nunca `ls` sin filtro ni `rm cache/*`.
7. **Git en `httpdocs`:** los repos son de `www-data` y git se niega («dubious ownership»). Leer: `git -c safe.directory=<ruta> --no-optional-locks …`. Escribir: como `www-data` y `umask 0002` (antes, `sg www-data -c "umask 0002; git -c safe.directory=<ruta> …"`, sin argumentos: el mensaje con `-F fichero`). Un `git` como otro usuario deja ficheros suyos en `.git` (arreglo: `chown -R www-data:www-data <ruta>/.git`). El push lo hace Carlos con su clave. No cambiar la config global de git.
8. **Editar PHP en `httpdocs`:** copia antes, editar una copia, `php -l` dentro del contenedor (`docker exec -i <foro>-web-1 php -l < copia`) y `cat copia > destino` (conserva inodo y propietario). Con el web en marcha, reemplazar un `.php` puede matar procesos de Apache (`Bus error` el 30-nov): mejor con el web parado; si no, con OK.
9. **Secretos:** no imprimir contraseñas de los compose, `config.php`, claves privadas ni `/z4/id_rsa`.
10. **Guardar el estado:** sección P del global; respaldo en `claude-config` (`agent-hz498/foros-hz470/`) con `sync.sh`.

## Estado (14-dic-2026)
- 8 foros en marcha (última foto: 5-dic). PHP 5.6.40 con mitigaciones, Docker 29.10.1, kernel 204, origen solo para Cloudflare, registro cerrado y spam ocultado, bots de IA reconocidos.
- **Al empezar una tarea aquí, lee `.claude/pendientes.md`**; los hechos comprobados, en `.claude/hechos.md` cuando hagan falta.
