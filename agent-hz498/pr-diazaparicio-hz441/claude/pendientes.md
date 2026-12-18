# Pendientes — pr-diazaparicio-hz441

Solo lo abierto. Incidente del 10-dic, disco y admins del 11-dic, caída del 11-dic (DDoS) y acceso de lectura: registrados en el historial del cliente (enlaces en el CLAUDE.md). Limpiado el 14-dic-2026.

## 16-dic-2026: hackeada de nuevo (en pausa por decisión de Carlos)
**Decisión de Carlos (16-dic, 16:21, por Telegram, respondiendo al aviso del hackeo):** «No hagas nada de momento. La pondremos estática pronto y ya cerramos ese server». No se contiene ni se apaga: el acceso remoto del atacante sigue abierto hasta entonces. No insistir ni escribir en URGENCIAS. Los puntos 1-3 y 5 esperan a que él retome la web estática.
Sesión: tarea `20261216-1616-caida-diaz-aparicio-despacho-de-abog`, https://claude.ai/code/session_01RiKWLiQBs55ADCy9MZ4MH6, id local f68210b1-1689-4bf3-a84f-a8d06200d6ba. Horas de Madrid (el log de nginx va en UTC).
- **Comprobado:** 10-dic 22:16:40, primeras peticiones `{source}<?=file_put_contents(…)` (188.166.81.135); 22:16:50, `/d9d6b2f24461.php` ya responde 200. Está instalado el plugin `sourcerer` (Regular Labs), que ejecuta ese código. También hay webshells con nombre `jce*` en `tmp/` e `images/`. 781 rutas PHP distintas (sin contar `index.php`) han respondido 200 desde entonces; no todas tienen por qué ser webshells. Spam servido a Googlebot desde el 11-dic (~6.900 páginas). `index.php` y `.htaccess` cambiados.
- **Acceso remoto abierto:** `/var/www/html/tmp/.c/gs -li … -e /bin/bash` (gsocket), PID 24693, www-data, desde el 14-dic 08:41:11. Sin indicios de salto al host (ni ficheros nuevos en /etc, /usr/local y cron, ni usuarios); visto con `agent`, sin root: no es concluyente.
- **Corte de hoy:** 403 vacíos de 16:09 a 16:14 durante un escaneo de 185.150.0.97 (17.118 peticiones desde las 15:49; carga 31). Vuelta a las 16:18. Quién devuelve ese 403: sin confirmar.
- **Pruebas:** `20261216-1616-caida/pruebas/` (logs, listado de ficheros con fechas, procesos) con `SHA256SUMS`. No subir a git.
1. **Contener (OK de Carlos + certificado root):** pruebas con root (`/proc/24693`, `tmp/.c`, webshells, con hash), snapshot en DigitalOcean y parar `web`.
2. **Credenciales expuestas** (lo que lee www-data en el contenedor `web`: `configuration.php`, quizá `../certs`): mirar, con OK, si alguna se usa en otro sitio.
3. Estática desde la copia del 2-jun, montada en un sitio aislado, no desde la web actual (cambia la Fase 1 de abajo; la Fase 0 tampoco puede salir de la web actual).
4. Vigía: `sin-aviso.txt` preparado y probado en seco (`20261216-1616-caida/vigia.diff`); falta OK para instalarlo y llevarlo al repo.
5. Documentar en el historial del cliente (skill `z4-incidente`), con OK. Corregir allí que las copias desde el 10-dic son limpias.

## Siguiente: pasar diazaparicio.com a estática (decidido por Carlos el 11-dic; el 13-dic, además, baja del servidor)
Por qué: el área de clientes no la usa nadie (último acceso de un cliente, 16-dic-2022; las cuentas de 2024 nunca entraron) y Joomla 3 + Ubuntu 18.04 con las mismas extensiones puede volver a hackearse. **Condición de Carlos: guardar la web en Joomla de forma que, si algún día el cliente la pide, se pueda volver a poner en un servidor.** Sesión propia; cada fase con su OK (no hay vía libre para esto).

**Fase 0 — Archivo de Joomla (revisada el 18-dic por el hackeo del 16-dic; es la vuelta atrás; nada se apaga sin esto):**
Nada sale de la web actual: ficheros, BD y copias de Akeeba están tocados desde el 10-dic a las 22:16. Origen: la copia completa de Akeeba del 2-jun (`/z4/web/maintenance/backups/site-diazaparicio.com-20260602-033002cest.zip`, 693.904.675 bytes, root 644, se lee con `agent`; comprobado el 18-dic). Es la que se restauró el 10-dic: sin webshells, pero vulnerable (`sourcerer`). En la carpeta de Drive ya está además la completa del 22-may (`site-diazaparicio.com-20260522-033001cest.zip`, 693.896.463 bytes), anterior al hackeo.
1. **Lo primero y más urgente** (el atacante sigue dentro del servidor donde está la copia): traer la del 2-jun a hz498 con `agent` (sin root) a una carpeta 700, `unzip -t` y `sha256sum`.
2. Opcional y recomendado: comparar por CRC (`unzip -lv`) con la del 22-may (bajarla con rclone en staging) y revisar los PHP que difieran.
3. Con root (certificado corto; en hz441 solo vale la CA de fichero: Carlos teclea su frase, no hay Touch ID ni YubiKey porque OpenSSH 7.6 no acepta claves `sk-`): `docker save` de las imágenes del compose (el 11-dic: `config_web`, `config_server`, `config_certs`, `config_backups`, `config_ocache`, `mysql:5.6`, `jwilder/docker-gen:0.7.3`, ~1,8 GB sin comprimir; confirmarlas en el compose) y tar de `/z4/web/config`. Los dos, por la propia conexión SSH hacia hz498: nada se queda en hz441. Apuntar los ID de las imágenes. Ojo: que el atacante no salió del contenedor no es concluyente, y `.env` puede estar expuesto (punto 2 del bloque del 16-dic).
4. Sin `mysqldump` ni copia nueva de Akeeba: la BD actual puede estar tocada. La buena va dentro del zip del 2-jun.
5. `SHA256SUMS` y `LEEME.txt`: la receta de abajo y el aviso de que es vulnerable por `sourcerer` (quitarlo o migrar a Joomla 5 antes de exponerla).
6. Subida a la carpeta [diazaparicio.com](https://drive.google.com/drive/folders/1FOWUrk729A940Ij6ev5vNrZO7tfmvy2x) de «backups webs». `mantenimientos@` ya es Gestor de contenido allí (comprobado el 18-dic). Vía recomendada (11-dic): copiar a staging-hz499 y `sudo -n /z4/web/maintenance/z4-drive.sh -y -c 1FOWUrk729A940Ij6ev5vNrZO7tfmvy2x …`, comprobar hashes y borrar de staging. Certificado root de staging con la CA del Mac o la YubiKey: recordar a Carlos que abra el portátil. Descartado: rclone en hz498 con la llave de `mantenimientos@`, que repartiría un secreto común.
- **Receta para volver a Joomla (va en el LEEME):** servidor nuevo con Docker → `docker load` de las imágenes → `/z4/web/config` → restaurar con Kickstart desde el zip del 2-jun → quitar `sourcerer` → apuntar el DNS. Advertencia: es Joomla 3 sin soporte; si el cliente la quiere de verdad, lo sensato es migrarla a Joomla 5 en ese momento, usando el archivo como origen.

**Fase 1 — Generar la estática (en agent-hz498, no en el servidor):**
1. Montar la copia del 2-jun en un sitio aislado con las imágenes de la Fase 0, escuchando solo en localhost. **Pregunta para Carlos:** staging-hz499 (recomendado: ya tiene Docker y no cuesta nada) o un droplet desechable. En esa copia, por BD, despublicar el módulo de login y el menú «Área clientes». En prod no se toca nada.
2. `wget --mirror --page-requisites --adjust-extension --convert-links` contra esa copia, con el nombre diazaparicio.com apuntando al contenedor; no contra la web pública, que sirve spam a Googlebot. Comprobar que no falta nada (`t3-assets`, imágenes, páginas legales, `robots.txt`, sitemap).
3. Formulario de contacto (Creative Contact Form). **Decidido (Carlos, 11-dic):** `mailto` con el correo y el teléfono del despacho.
4. Comprobar: sin enlaces rotos, y capturas con Playwright de cada página de la estática frente a la copia montada.

**Fase 2 — Publicar (con Carlos presente; toca DNS):**
1. Hosting: Cloudflare Pages (el dominio ya pasa por Cloudflare). **Antes, mirar en cuál de las dos cuentas está el dominio** (`tech@` o `tech.team@`; regla F).
2. Cambiar el DNS al proyecto de Pages. Vuelta atrás: registro A a 178.128.207.70 (el droplet sigue encendido).
3. Site24x7 (monitor `355051000000488003`): revisar que la comprobación sigue valiendo.

**Fase 3 — Apagar (2-4 semanas después, con OK):**
1. Apagar el droplet (sin destruirlo) y, pasado el plazo, destruirlo junto con el snapshot del 13-nov (infectado).
2. Bajas: Z4 Servers, `~/.ssh/config`, carpeta del proyecto, `proyectos.txt` de `claude-config`.
3. Agentes IA: desaparece la única excepción de la CA de fichero (hz441), así que deja de bloquear su baja. La YubiKey ya está (15-dic), y los otros servidores siguen aceptando la CA de fichero (`SHA256:0CmgcBl…`, comprobado el 11-dic), que los abre sin Touch ID. **Pregunta para Carlos** (recomendación del 11-dic, sin respuesta): quitarla de ellos ya, sin esperar a la Fase 3.
4. **Decidido (Carlos, 11-dic):** no se avisa al cliente. Si algún día pide la web, se le vuelve a poner su Joomla desde el archivo.

## Esperan a Carlos
- Imágenes de Docker: `docker system df` dice 1,6 GB recuperables; no se tocan (hacen falta para la Fase 0, punto 3).
- Cerrado el 11-dic (apuntarlo en el historial del cliente, entrada del 11-dic, con el punto 5 del bloque del 16-dic): la prueba de la alerta de disco **llegó** a tech@; las copias de Akeeba a Drive **no se arreglan** (Drive no tiene nada posterior al 24-may, aunque la nota decía «desde el 2-jun»).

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
