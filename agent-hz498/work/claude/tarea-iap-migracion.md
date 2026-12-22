# Tarea: IAP migración - de Dinahosting a iap-hz512

Chat: «IAP migración - A.4/A.5 y camino al corte» · https://claude.ai/code/session_01RiKWLj9FD2AaQyWfEdUCg6 · `claude --resume 89990c12-1a1a-4ded-abb9-d52fc586d98d`. Creado: 21-dic-2026, 21:3x. Último «Qué necesito de ti» usado: [3].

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

## Hallazgos del 21-dic
- 2087 (phpMyAdmin, apagado) acepta conexiones por IPv6 y no por IPv4. Lo cierra ufw; el Edge Firewall de OVH no cubre IPv6.
- `z4-alta-logs.sh` se pararía aquí: su filtro de contraseñas salta con los logs de nginx y MySQL. La ACL de logs ya existe desde el 14-dic.
- Disco: 88 GB libres; la cuenta de Dinahosting ocupa 33 GB (19-dic). Tras copiar quedarían unos 55 GB, menos del doble (66) que pide la regla de Carlos del 13-dic.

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

## Comprobado como root el 21-dic, 21:52-21:55 (solo lectura)
- Reglas de DOCKER-USER válidas (`iptables-restore --test`). 2087 por IPv6: es docker-proxy. PHP 8.3.37, nginx 1.30.9, MySQL 8.4.0; subida máxima 16 MB en PHP y 20 MB en nginx. iap-hz512 llega al SSH de Dinahosting.
- Origen: el certificado del 21-dic 20:55 caducó a las 21:54; hace falta otro. `authorized_keys` de Dinahosting solo admite agent-hz498 y agent-hz511.

## Siguiente paso exacto
Con la «vía libre»: bloque B (pedir `root-iap` y a Carlos delante para SSH y firewall), C y D. El corte, cuando Carlos diga que está listo.

## Esperando a Carlos ([3], 22-dic)
1. Vía libre al plan mejorado. 2. Contraseña de UpdraftPlus escrita en Migraciones web: quitarla. 3. Pocos leads en diciembre: ¿se mira en su propio chat?

## Documentación en Drive
Nada nuevo todavía: no se ha cambiado nada. Al ejecutar: iap-hz512, historial de IAP y Z4 Servers.
