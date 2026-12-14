# Pendientes — pr-diazaparicio-hz441

Solo lo abierto. Incidente del 10-dic, disco y admins del 11-dic, caída del 11-dic (DDoS) y acceso de lectura: registrados en el historial del cliente (enlaces en el CLAUDE.md). Limpiado el 14-dic-2026.

## Siguiente: pasar diazaparicio.com a estática (decidido por Carlos el 11-dic; el 13-dic, además, baja del servidor)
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
1. Confirmar que llegó a tech@ el correo de prueba de la alerta de disco (11-dic, 00:48:41, «AVISO: disco al 54 % en diazaparicio-com»; lo aceptó el SMTP; puede estar en spam).
2. Copias de Akeeba a Drive: fallan desde el 2-jun con «Error 403: Insufficient permissions for the specified parent» (la cuenta de Google de Akeeba perdió el permiso de escritura en la carpeta). **Aplazado:** sobra si la web pasa a estática; el archivo va por `z4-drive.sh` (Fase 0).
3. Imágenes de Docker: `docker system df` dice 1,6 GB recuperables; no se tocan (hacen falta para la Fase 0, punto 3).

## Certificados de lectura
1. Comprobar que el aviso de renovación del 28-dic (`trig_013FnS6qe9rXixkt3weXhyJZ`, pensado para los `agent-*` que caducan el 5-ene) incluye hz441, cuyo `agent-diazaparicio` caduca el 11-ene-2027. Firma (solo CA de fichero): `Z4_CA=~/.ssh/z4-ca-usuarios z4-firma agent-diazaparicio +25d ~/.ssh/z4-ca-mac/llaves/z4-pr-diazaparicio-hz441.pub "Lectura de Claude en hz441"`; una sesión normal (no `tg-*`) guarda el `-cert.pub` y prueba `ssh pr-diazaparicio-hz441 true`.
2. Script `z4-certs-estado` (tarea aparte, con OK de Carlos): lista cada alias de `~/.ssh/config` con su certificado de lectura (falta / caduca en N días) y avisa. Proponer antes pros y contras.

## Limpieza más adelante (Claude, con OK)
- Snapshot de DO del 13-nov (backup convertido; 1,56 $/mes): borrarlo hacia el 24-dic si la web sigue estable (o en la Fase 3).
- `/z4/web/httpdocs.infectado-20261210` (1,8 GB, root 700) y `/z4/backup/z4joomla-infectada-20261210.sql.gz`: borrar a la vez.
- Incrementales de Akeeba del 23-nov al 9-dic (infectadas, ~35 MB): no entraron en el OK del 11-dic (era «jul a 22-nov»).
- Copias `.bck-20261210` de `docker-compose.yml` y `certbot/scripts/nginx-reload.sh`.
- El contenedor `sftp` (parado, `restart=no`, comentado en el compose): `docker rm sftp` cuando Carlos quiera.
- Cuando se apague: `/root/z4-copias-infectadas-borradas-20261211.txt` y `/root/z4-joomla-admins-antes-20261211.sql` (copia de los admins de Joomla; vuelta atrás `mysql z4joomla <` esa copia) se van con el droplet.
