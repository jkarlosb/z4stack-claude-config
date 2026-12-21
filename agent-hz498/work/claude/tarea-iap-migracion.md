# Tarea: IAP migración - de Dinahosting a iap-hz512

Chat: «IAP migración - A.4/A.5 y camino al corte» · https://claude.ai/code/session_01RiKWLj9FD2AaQyWfEdUCg6 · `claude --resume 89990c12-1a1a-4ded-abb9-d52fc586d98d`. Creado: 21-dic-2026, 21:3x. Último «Qué necesito de ti» usado: [1].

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

## Siguiente paso exacto
Con el OK de Carlos al plan y su certificado `root-iap` (1 h), ejecutar el plan desde el paso 0. Antes, si da el OK, afinar el filtro de `z4-alta-logs.sh`.

## Esperando a Carlos ([1], 21-dic)
1. OK al plan de A.4/A.5/A.9 y firma, cuando esté delante. 2. OK a afinar el filtro de `z4-alta-logs.sh`. 3. Disco: seguir con 100 GB o ampliar. 4. Las 19 sugerencias de «Ciclo de vida web» (del 15-dic).

## Documentación en Drive
Nada nuevo todavía: no se ha cambiado nada. Al ejecutar: iap-hz512, historial de IAP y Z4 Servers.
