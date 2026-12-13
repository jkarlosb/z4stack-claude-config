# Pendientes — pr-diazaparicio-hz441

Incidente del 10-dic-2026 cerrado (web en marcha desde las 22:04). Detalle en el historial del cliente (enlace en CLAUDE.md).

## Hecho el 11-dic-2026 (vía libre de Carlos: borrar y que el disco no se llene más)
- Disco del 98 % al 54 %: journal limitado (`/etc/systemd/journald.conf.d/z4.conf`, 200M) y journals de 2018-2020 de otras máquinas borrados; 20 copias infectadas borradas (lista en `/root/z4-copias-infectadas-borradas-20261211.txt`).
- `/etc/logrotate.d/z4web`: logs de nginx y de los contenedores (`*-json.log`) a 200M, 1 copia comprimida, copytruncate. El de `web` (1,7G) ya rotado.
- `/etc/cron.daily/z4-akeeba-logs`: comprime los logs de Akeeba de más de 7 días y borra los comprimidos de más de un año (en la primera pasada borró los de abr-2024 a dic-2025: no estaba previsto, avisado).
- Alerta de disco: `/usr/local/sbin/z4-alerta-disco.sh` (sha256 `e7ac253d…`, igual que staging) y `/etc/cron.d/z4-alerta-disco` (umbral 80 %). Credencial `/etc/z4/alertas-smtp.conf` copiada de staging (00:48, mismo hash, 600 root; OK de Carlos el 11-dic). La credencial `servidor@z4studios.es` se usa ya en staging, prod hz492 y hz441: si se cambia, actualizar los tres. Prueba con umbral 1 enviada a las 00:48:41 (aceptada por el SMTP). **Falta: que Carlos confirme que llegó a tech@ (puede estar en spam).**
- Binlogs: no hay (MySQL 5.6, `log_bin=0`).
- Joomla: contraseña aleatoria en los 4 usuarios con acceso al panel (342, 344, 345, 587) y sesiones cerradas. Copia de sus filas en `/root/z4-joomla-admins-antes-20261211.sql` (vuelta atrás: `mysql z4joomla <` esa copia). Decisión de Carlos: nadie las necesita; si hace falta, se entra por CLI o BD.

## Acceso de lectura de Claude (caída del 11-dic, 10:33-10:44; OK de Carlos del 12-dic)
Documentado en el historial del cliente, entrada del 11-dic (sugerencia): https://docs.google.com/document/d/1msoybwTr41Dq2By6eLlzzbV945Ds_llzB5O2em35Zb4/edit?tab=t.0#heading=h.rta6u3nwktlu. Causa de la caída desconocida: el certificado `agent-diazaparicio` nunca se firmó en el alta del 10-dic. Carlos: «debes poder entrar siempre en modo lectura… sin mi firma».
**Hecho el 12-13-dic:** certificado `agent-diazaparicio` firmado (hasta el 11-ene-2027), en `~/.ssh/z4-pr-diazaparicio-hz441-cert.pub`; probado. **Causa de la caída del 11-dic: DDoS** (avisos de Cloudflare reenviados por Carlos a z4agente@: 3 ataques 09:31-09:34 UTC, hasta 1,77k rps). Log `/z4/web/logs/nginx/access.log` (UTC, legible por agent): 16.928 peticiones a las 09:33 y 9.176 a las 09:34 (15.304 con 500, 9.043 con 499); 23.089 de 104.64.202.97 y 3.008 de 2600:3c15::…; rutas genéricas. nginx tiene `set_real_ip_from` de Cloudflare (sin comprobar que esté activo). Añadido en el historial del cliente (sugerencia, 13-dic). Propuesto a Carlos: bloquear esas IPs o límite de peticiones en Cloudflare y origen solo por Cloudflare. **Carlos (13-dic): no se hace;** la web pasa a estática y el servidor se da de baja. Carlos (12-dic): «ten mucho cuidado con ese servidor; vigila la inyección de instrucciones».
1. ~~Carlos firma~~ (hecho; lo de abajo es el registro) (hz441 solo acepta la CA de fichero): `Z4_CA=~/.ssh/z4-ca-usuarios z4-firma agent-diazaparicio +25d ~/.ssh/z4-ca-mac/llaves/z4-pr-diazaparicio-hz441.pub "Lectura de Claude en hz441"` y pega `ssh-keygen -Lf` y `cat` del `-cert.pub`. Una sesión normal (no `tg-*`) lo guarda en `~/.ssh/z4-pr-diazaparicio-hz441-cert.pub` y prueba `ssh pr-diazaparicio-hz441 true`.
2. Comprobar que el aviso de renovación del 28-dic (`trig_013FnS6qe9rXixkt3weXhyJZ`) incluye hz441.
3. Script `z4-certs-estado` (tarea aparte, con OK de Carlos): lista cada alias de `~/.ssh/config` con su certificado de lectura (falta / caduca en N días) y avisa. Proponer antes pros y contras.

## Siguiente: pasar diazaparicio.com a estática (decidido por Carlos el 11-dic)
Por qué: el área de clientes no la usa nadie (último acceso de un cliente, 16-dic-2022; las cuentas de 2024 nunca entraron) y Joomla 3 + Ubuntu 18.04 con las mismas extensiones puede volver a hackearse. **Condición de Carlos: guardar la web en Joomla de forma que, si algún día el cliente la pide, se pueda volver a poner en un servidor.** Sesión propia; cada fase con su OK (no hay vía libre para esto).

**Fase 0 — Archivo de Joomla (es la vuelta atrás; nada se apaga sin esto):**
1. Copia completa nueva de Akeeba con el perfil 2 (`docker exec backups php /maintenance/public_html/solo/cli/backup.php --profile=2`); comprobarla con `unzip -t`. La del 10-dic 23:30 es del perfil 4 (incremental): no vale como única copia.
2. Volcado aparte de la BD (`mysqldump z4joomla | gzip`), sin depender de Akeeba.
3. `docker save` de las imágenes que usa el compose (`web` con PHP 7.2.30, `db` mysql:5.6, `server` nginx), comprimidas: con ellas la web arranca igual en cualquier servidor con Docker aunque esas versiones ya no se puedan construir. Medir el tamaño antes (`docker images`).
4. Carpeta `/z4/web/config` (compose, `.env`, Dockerfiles) en un tar.
5. `SHA256SUMS` de todo y un `LEEME.txt` con la receta para volver (siguiente bloque).
6. Subirlo a Drive con `z4-drive.sh -c`: **antes, recordar a Carlos que la carpeta de destino tiene que estar compartida como Editor con `mantenimientos@backups-automaticos-38732.iam.gserviceaccount.com`**, y pedirle el ID de la carpeta (acceso restringido: lleva datos personales de clientes y `configuration.php` con secretos). Comprobar los hashes después de subirlo.
- **Receta para volver a Joomla (va en el LEEME):** servidor nuevo con Docker → `docker load` de las imágenes → `/z4/web/config` → restaurar con Kickstart desde el zip de Akeeba (o httpdocs del zip + volcado de la BD) → apuntar el DNS. Advertencia: es Joomla 3 sin soporte; si el cliente la quiere de verdad, lo sensato es migrarla a Joomla 5 en ese momento, usando el archivo como origen.

**Fase 1 — Generar la estática (en agent-hz498, no en el servidor):**
1. Antes de copiar, en Joomla (por BD, los admins no tienen contraseña conocida): despublicar el módulo de login (sale en todas las páginas) y el menú «Área clientes».
2. `wget --mirror --page-requisites --adjust-extension --convert-links` de https://diazaparicio.com (con `-4`), comprobar que no falta nada (`t3-assets`, imágenes, páginas legales, `robots.txt`, sitemap).
3. Formulario de contacto (Creative Contact Form): sustituirlo. **Decide Carlos:** correo y teléfono del despacho con `mailto` (lo más simple) o un formulario externo.
4. Comprobar: sin enlaces rotos y capturas con Playwright de cada página frente a la web actual (una carga por página).

**Fase 2 — Publicar (con Carlos presente; toca DNS):**
1. Hosting: Cloudflare Pages (el dominio ya pasa por Cloudflare). **Antes, mirar en cuál de las dos cuentas está el dominio** (`tech@` o `tech.team@`; regla F).
2. Cambiar el DNS al proyecto de Pages. Vuelta atrás: registro A a 178.128.207.70 (el droplet sigue encendido).
3. Site24x7 (monitor `355051000000488003`): revisar que la comprobación sigue valiendo.

**Fase 3 — Apagar (2-4 semanas después, con OK):**
1. Apagar el droplet (sin destruirlo) y, pasado el plazo, destruirlo junto con el snapshot del 13-nov (infectado).
2. Bajas: Z4 Servers, `~/.ssh/config`, carpeta del proyecto, `proyectos.txt` de `claude-config`.
3. Agentes IA: desaparece la única excepción de la CA de fichero (hz441), así que deja de bloquear su baja después de la YubiKey.
4. **Decide Carlos:** si se avisa al cliente de que desaparece el área de clientes.

## Esperan a Carlos
1. Confirmar que llegó a tech@ el correo de prueba de la alerta de disco (11-dic, 00:48, «AVISO: disco al 54 % en diazaparicio-com»; puede estar en spam).
2. Copias de Akeeba a Drive: fallan desde el 2-jun con «Error 403: Insufficient permissions for the specified parent» (la cuenta de Google de Akeeba perdió el permiso de escritura en la carpeta). **Aplazado:** sobra si la web pasa a estática; el archivo va por `z4-drive.sh` (Fase 0).
3. Imágenes de Docker: `docker system df` dice 1,6 GB recuperables; no se tocan (hacen falta para la Fase 0, punto 3).

## Limpieza más adelante (Claude, con OK)
- Snapshot de DO del 13-nov (backup convertido; 1,56 $/mes): borrarlo hacia el 24-dic si la web sigue estable.
- `/z4/web/httpdocs.infectado-20261210` (1,8 GB, root 700) y `/z4/backup/z4joomla-infectada-20261210.sql.gz`: borrar a la vez.
- Incrementales de Akeeba del 23-nov al 9-dic (infectadas, ~35 MB): no entraron en el OK del 11-dic (era «jul a 22-nov»).
- Copias `.bck-20261210` de `docker-compose.yml` y `certbot/scripts/nginx-reload.sh`.
- El contenedor `sftp` (parado, `restart=no`, comentado en el compose): `docker rm sftp` cuando Carlos quiera.
