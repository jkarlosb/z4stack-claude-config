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

**18-12-2026, 21:2x-22:0x: decisiones de Carlos** (sesión «diazaparicio estático - Fase 0 en droplet aislado (regla agent-hz498 sagrado)», https://claude.ai/code/session_01RiKWLn9EZJoDdUPfQ1UsU1, id local 99427924-905b-5c57-8a82-abc49f7f1b7b):
- **Aislar todo lo que tenga riesgo; agent-hz498 es sagrado, como su Mac** (regla en el CLAUDE.md global, H). Nada de hz441 (ni la copia del 2-jun) entra en agent-hz498, staging-hz499 ni otro servidor nuestro. No fiarse de nada que se lea aquí.
- **Todo en un droplet desechable** (descartados staging y el propio hz441: el atacante podría alterar lo que se genere allí). Si dudamos, se resetea entero y se rehace desde una copia antigua. **Lo crea Carlos** en el panel de DigitalOcean; llave dedicada de Claude: `~/.ssh/z4-aislado-diazaparicio` (`SHA256:EBX01UiQtBH5fNJ8EdYkgA1rHMiQM9Gf3HRXJU6U9tM`), sin ninguna otra credencial nuestra dentro.
- **Origen: la copia completa del 22-may que ya está en Drive** (anterior al hackeo; la web no cambia desde 2022; 8 KB de diferencia con la del 2-jun). **hz441 no se toca** y no se compara con la del 2-jun.
- **El zip entra al droplet en tubería** desde staging-hz499 (`rclone cat` con sudo → SSH → droplet), sin escribirse en disco en staging ni en agent-hz498. Hace falta un certificado root corto de staging (recordar a Carlos que abra el portátil).
- **19-12-2026, 04:1x (Carlos, misma sesión):** el droplet, **sin nombre clave ni fila en Z4 Servers** (es temporal); **lo crea Carlos el 19-dic** (datos: Frankfurt, Ubuntu 24.04, Basic 2 GB/1 CPU, solo la llave `z4-aislado-diazaparicio`, sin backups ni monitoring; me pasa la IP). **Pruebas del 16-dic** (`20261216-1616-caida/pruebas/`, 14 MB, en agent-hz498): OK a subirlas en tubería a la carpeta de Drive de diazaparicio.com, comprobar el hash allí y borrarlas de agent-hz498; con el mismo certificado root corto de staging (OK), que se pide cuando haga falta.

**Fase 0 — Archivo de Joomla, en el droplet (OK de Carlos al plan, 18-dic; es la vuelta atrás; nada se apaga sin esto):**
1. Carlos crea el droplet (datos en el chat de la sesión de arriba). Claude: entrada en `~/.ssh/config` sin reenvíos (`ForwardAgent no`, `ClearAllForwardings yes`), ufw solo con SSH desde 54.38.78.60 y Docker con versión fija.
2. Imágenes desde las oficiales fijadas por digest (`php:7.2-apache`, `mysql:5.6`) con las extensiones que pida Joomla 3.10; `docker save` y `SHA256SUMS`. **Antes de que entre el zip en el droplet.** Si PHP 7.2 no se construye, avisar a Carlos antes de pensar en nada de hz441.
3. `LEEME.txt` (receta de abajo y aviso de `sourcerer`) y el compose.
4. Subirlos a la carpeta [diazaparicio.com](https://drive.google.com/drive/folders/1FOWUrk729A940Ij6ev5vNrZO7tfmvy2x) de «backups webs» en tubería (droplet → staging, `rclone rcat` con sudo), sin disco por el camino. Por comprobar antes: cómo llama `z4-drive.sh` a rclone (config y remoto) y si `z4-root-sesion` deja pasar la tubería. Comprobar los hashes en Drive. El zip del 22-may ya está allí.
- **Receta para volver a Joomla (va en el LEEME):** servidor nuevo con Docker → `docker load` de las imágenes → compose → restaurar con Kickstart desde el zip del 22-may → quitar `sourcerer` → apuntar el DNS. Advertencia: es Joomla 3 sin soporte; si el cliente la quiere de verdad, lo sensato es migrarla a Joomla 5 en ese momento, usando el archivo como origen.

**Fase 1 — Generar la estática, en el mismo droplet:**
1. Zip del 22-may en tubería desde Drive; `unzip -t` y hash frente al de Drive.
2. Restaurar con Kickstart, escuchando solo en localhost del droplet. Por BD: despublicar el módulo de login y el menú «Área clientes», y desactivar `sourcerer`.
3. `wget --mirror --page-requisites --adjust-extension --convert-links` contra esa copia, con diazaparicio.com apuntando al contenedor. Comprobar que no falta nada (`t3-assets`, imágenes, páginas legales, `robots.txt`, sitemap).
4. Formulario de contacto (Creative Contact Form). **Decidido (Carlos, 11-dic):** `mailto` con el correo y el teléfono del despacho.
5. Comprobar **en el droplet** (Playwright ahí, no en agent-hz498): sin enlaces rotos, capturas de cada página de la estática frente a la copia montada, y sin scripts ni enlaces a dominios extraños.
6. Cómo llega la estática a Cloudflare Pages sin pasar por agent-hz498: se decide en la Fase 2.

**Fase 2 — Publicar (con Carlos presente; toca DNS):**
1. Hosting: Cloudflare Pages (el dominio ya pasa por Cloudflare). **Antes, mirar en cuál de las dos cuentas está el dominio** (`tech@` o `tech.team@`; regla F).
2. Cambiar el DNS al proyecto de Pages. Vuelta atrás: registro A a 178.128.207.70 (el droplet sigue encendido).
3. Site24x7 (monitor `355051000000488003`): revisar que la comprobación sigue valiendo.

**Fase 3 — Apagar (2-4 semanas después, con OK):**
1. Apagar el droplet (sin destruirlo) y, pasado el plazo, destruirlo junto con el snapshot del 13-nov (infectado).
2. Bajas: Z4 Servers, `~/.ssh/config`, carpeta del proyecto, `proyectos.txt` de `claude-config`.
3. Agentes IA: desaparece la única excepción de la CA de fichero (hz441), así que deja de bloquear su baja. La YubiKey ya está (15-dic), y los otros servidores siguen aceptando la CA de fichero (`SHA256:0CmgcBl…`, comprobado el 11-dic), que los abre sin Touch ID. **Decidido (Carlos, 18-dic, en la sesión «Niveles de acceso y diagnóstico Claude»): baja de la CA de fichero ya** (plan en `work/.claude/pendientes.md`). Con el plan del droplet ya no hace falta root aquí: hz441 no la bloquea; su lectura vale hasta el 11-ene.
4. **Decidido (Carlos, 11-dic):** no se avisa al cliente. Si algún día pide la web, se le vuelve a poner su Joomla desde el archivo.

## Esperan a Carlos
- Imágenes de Docker de hz441: ya no hacen falta (18-dic: las imágenes salen de las oficiales en el droplet); se van con el servidor.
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
