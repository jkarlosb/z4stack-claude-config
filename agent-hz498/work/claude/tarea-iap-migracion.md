# Tarea: IAP migración - de Dinahosting a iap-hz512

Chat: «IAP migración - A.4/A.5 y camino al corte» · https://claude.ai/code/session_01RiKWLj9FD2AaQyWfEdUCg6 · `claude --resume 89990c12-1a1a-4ded-abb9-d52fc586d98d`. Creado: 21-dic-2026, 21:3x. Último «Qué necesito de ti» usado: [7].

## Objetivo y alcance
- Llevar www.internationalacademicprograms.es (IAP, VIP n.º 2) de Dinahosting a iap-hz512 con z4stack, sin perder leads. Este chat sigue hasta que esté migrada.
- Prisa: caídas del 18, 20 y 21-dic por el servidor compartido de Dinahosting. Esas caídas y el trato con Dinahosting los llevan su sesión y Carlos: no tocar.
- Fuera: nginx en z4studios-com-hz455 y PR.

## Aprobado por Carlos (antes de este chat; detalle en pendientes → «Migración de IAP a iap-hz512»)
- 13 y 14-dic: tres accesos de Claude; A.4/A.5 con él delante; traer a la rama de IAP solo lo general de prnoticias.com (bca4a12, 205551e, 9baadf4), sin unir a master.
- 15-dic: logs para la lectura, opción (a)+(b), primero aquí con el root de A.4/A.5; subir la rama, no antes de A.4/A.5.
- 21-dic: abrir esta tarea. Nada en servidores ni en la web sin plan y OK.

## Hecho
- 21-dic, 21:34-21:36: estado real de iap-hz512 comprobado en solo lectura; plan de A.4/A.5/A.9 escrito en `~/work/iap-hz512/20261210-1233-iap-migracion-z4stack/plan-a4-a5-20261221.md`. Nada cambiado en el servidor.

## Camino hasta el corte
1. **Cerrar el servidor** (A.4, A.5, logs, A.9, bloquear ubuntu). Carlos delante; root 1 h.
2. **Completar el stack:** cherry-picks, subir la rama (Carlos, desde su Mac), copias con rclone, alerta de disco. Root corto.
3. **Primera copia desde Dinahosting:** SSH del panel (Carlos) y certificados. Antes, exportar WP Rocket, Rank Math, Forminator y Cloudflare. Copia limitada y en hora tranquila, sin guardar nada en agent-hz498. `u:agent:---` en wp-config.php. Mirar Varnish de WP Rocket y las reglas de `.htaccess` (nginx no las lee).
4. **Pruebas con /etc/hosts:** páginas, formulario, correo, captcha, GA4/GTM con y sin cookies, robots.txt, verificación de Search Console, redirección sin www con `:443`.
5. **Corte:** fecha de Carlos y aviso a Borja, Aida y Nuria. Congelar la edición, última copia (BD con los leads), IP en Cloudflare (tech@), certificado real, `FILTER_CLOUDFLARE_IPS=true`, camino del lead. Vuelta atrás: IP anterior en Cloudflare; los leads entrados después se pasan a mano.
6. **Después:** Dinahosting intacto un par de semanas, Site24x7 VIP, quitar WAF Edit del token, revisión y mantenimiento, documentación.

## Decisiones de Carlos (21-dic, 21:5x, qn1)
- **100 GB valen**: basta con que quede sitio para copiar los 33 GB. **Aviso por correo si la web se acerca a 45 GB** (tope contratado); solo avisar, nunca limitar. Hacerlo antes de cerrar esta tarea.
- Filtro de `z4-alta-logs.sh`: OK, hecho y con commit en claude-config; sin instalar.
- «Ciclo de vida web»: lo lleva él, no volver a preguntarlo.
- **Aún sin OK al plan.** Quiere verlo a alto nivel, con el protocolo que se usa y si se modifica o se crea uno. Piensa dar «vía libre reglas Z4»; **la IP en Cloudflare la cambia él**, y en ese momento la copia tiene que ser exactamente igual que la original.
- Ha dado acceso al original (SSH del panel abierto) y root en el nuevo (certificado hasta las 22:48 del 21-dic).

## Plan presentado (21-dic, espera OK)
`~/work/iap-hz512/20261210-1233-iap-migracion-z4stack/plan-migracion-iap-20261221.md` (bloques A a F); el detalle de SSH y firewall, en `plan-a4-a5-20261221.md`.
Protocolo (22-dic): uno solo, z4stack → «[Proto] deployment» → Opción 1; el cambio de IP, con Migraciones web → «Mover una web… con acceso SSH» → Producción. Carlos no quiere documento ni apartado específico.

## 22-dic (qn2 de Carlos)
- Protocolo nuevo: **NO** («quiero algo más genérico»). Plan: «Tiene buena pinta, de momento OK a la espera de que hagas un análisis nuevo por si hay mejoras». La frase de vía libre, aún no.
- Análisis hecho: apartado «Mejoras del 22-dic» del plan. Lo principal: el original es MariaDB 11.4.13 (el stack, MySQL 8.4.0); 483 redirecciones en `.htaccess`; certificado por DNS (TXT de Carlos); subidas a 20 MB; ensayo general cronometrado.
- Bloque A hecho (14:36-14:39, solo lectura): WordPress 7.2, núcleo intacto, PHP 8.3.38, 33 GB (32 de uploads), 174.183 ficheros, BD 1,6 GB en 80 tablas. Certificado `web-iap-dinahosting` hasta las 16:35 del 22-dic: `web-dina-cert.pub` y `ssh_dina` en la carpeta de la tarea.
- Leads: diciembre, 4 envíos, 3 con datos de Z4 (3, 18 y 19-dic); el último sin ellos, el 5-dic. Mismo periodo de 2025: 8.

## 22-dic, 14:4x-14:50 (qn3 y qn4 de Carlos)
- **Vía libre reglas Z4** al plan [3] (14:4x); la paró con «para» para recordar los puertos; la retoma al confirmar KVM y sesión.
- Certificado `root-iap` hasta las 17:42 del 22-dic. Alias de Carlos (akuario): `iap-hz512`. Su sesión SSH, abierta a las 14:47:44 (comprobado en el journal). KVM: hoy sin entrada en el journal.
- Hecho: `z4-logs` instalado y probado (deshacer: `rm /usr/local/sbin/z4-logs /etc/sudoers.d/z4-agent-logs`). Red sin tocar. En Dinahosting solo lectura; `rrsync` existe allí.
- Skill global de migraciones: la pide Carlos; enseñarle el texto antes de crearla.
- Contraseña de UpdraftPlus en Migraciones web: borrarla yo como sugerencia y pasarle el enlace para aceptarla.
- Google Ads de IAP: mirarlo ahora en otro chat, solo lectura; los arreglos en la web, después de la migración (OK de Carlos).

## 22-dic, 14:50-14:53: A.4/A.5 aplicado (Carlos: «lo hacemos sin eso», sin KVM; «cierra ya el 22 y probamos y me voy y te dejo vía libre»)
- SSH solo en 22512, ufw y DOCKER-USER activos, 2087 cerrado también en IPv6. Carlos entró por el 22512 a las 14:51:45. Copia y `vuelta.sh`/`vuelta-22.sh` en `/root/z4-copias/20261222-migracion/a4a5/`. Vuelta atrás automática cancelada a las 14:54 (Carlos confirmó: por el 22 no, por el 22512 sí).
- Alias de agent-hz498 en 22512 (copia `~/.ssh/config.bck-20261222-iap22512`).
- PHP: subidas a 20 MB. Rama de IAP: ad5cc7e, bc108a1 y b5399a0 (los tres cherry-picks), sin push.
- Migraciones web: la 1.ª contraseña, sugerencia enviada (`#heading=h.3t3vssk0jh75`); la 2.ª (`#heading=h.tdze495pvmx6`), dentro de una sugerencia ajena sin aceptar, falta.
- Firewall de OVH: lo pone Carlos al final (22512, 80 y 443 SYN; 19 denegar SYN).
- No bloquear `ubuntu` hasta que Carlos pruebe la KVM.

## 22-dic, 14:54-14:58: VÍA LIBRE (Carlos: «via libre reglas z4!»; «las sugerencias al final») y A.9
- Límites: no congelar el original, no tocar Cloudflare, no bloquear `ubuntu` (espera a la KVM), no push. Certificados `root-iap` y `web-iap-dinahosting` hasta las 06:53 del 23-dic.
- Reiniciado dos veces. La 1.ª, nginx (`server`) no volvió: no atiende la parada, Docker lo mata (137) y lo marca parado a mano; con `unless-stopped` no arranca. Arreglado con `restart: always` (84cf88c); la 2.ª, los cuatro contenedores vuelven solos y puertos bien. **Puede pasar en los demás z4stack (PR incluida): decírselo a Carlos; no tocar.**

## 22-dic, 15:00-15:04: copia preparada y redirecciones
- **Error mío:** al reiniciar `web` a las 14:52, la imagen de WordPress puso su núcleo en `httpdocs` y su instalador quedó abierto a internet hasta las 15:01. Nadie entró (registro de nginx; BD con 0 tablas). Cerrado: 80 y 443 solo desde agent-hz498 y la IP de Carlos (143.131.253.12). **En el corte, reabrir:** copias `*.web-publica` en `/root/z4-copias/20261222-migracion/`.
- Llave temporal en Dinahosting (solo lectura, solo `www`, solo desde iap-hz512): quitarla al acabar = restaurar `~/.ssh/authorized_keys.z4-20261222`. Privada en iap-hz512, `/root/.ssh/z4-iap-origen`.
- Programado: ficheros a las 00:30 (iap-hz512, `z4-iap-copia.timer`, log `copia.log`, límite 06:30); BD a las 02:00, tras los ficheros (agent-hz498, `systemctl --user` `z4-iap-bd.timer`, `copia-bd.sh`, log `copia-bd.log`). La estructura (80 tablas) ya entra en MySQL 8.4.
- Redirecciones: `redirecciones/` (script, map y comparación). Puestas en `conf.d/z4-iap-redirecciones.conf` y `z4custom.d/main_server.location_root.conf` de iap-hz512; ninguna de las dos va en git. Ojo: el original tiene `/pt-br/` hacia el dominio sin barra final, redirección rota de origen.

## Siguiente paso exacto
1. Comparar `redirecciones/original-20261222.tsv` con `nuevo-20261222.tsv`. 2. Por la mañana: logs de las dos copias; comparar ficheros y BD; wp-config; pruebas; ensayo. 3. Aviso de 45 GB y copias a Drive. 4. Drive: iap-hz512, historial de IAP, Z4 Servers; CLAUDE.md (puerto 22512). 5. Skill de migraciones y mensaje de Google Ads.

## Esperando a Carlos ([7], 22-dic; se ha ido, vía libre)
1. Firewall de OVH (22512, 80 y 443 SYN; 19 denegar SYN). 2. KVM y luego bloquear `ubuntu`. 3. TXT del certificado HTTPS. 4. Clave SMTP de avisos en el servidor. 5. Aceptar sugerencias de Migraciones web (falta enviar la 2.ª). 6. OK al texto de la skill. 7. `restart` de nginx en los demás servidores.

## Documentación en Drive
Nada nuevo todavía: no se ha cambiado nada. Al ejecutar: iap-hz512, historial de IAP y Z4 Servers.
