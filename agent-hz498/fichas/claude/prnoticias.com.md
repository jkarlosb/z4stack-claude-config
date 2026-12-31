# Ficha: prnoticias.com (PR)
<!-- z4-ficha (lo leen los hooks)
nombres: prnoticias.com, prnoticias, pr noticias, PR
ssh: pr-prnoticias-hz492, staging-hz499
-->
Cómo está la web HOY. El historial, los hardcodeos y los pasos de mantenimiento viven en Drive y aquí solo se enlazan. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Sin contraseñas ni tokens.

**Revisada:** 24-dic-2026, 17:05, **solo con la documentación**: Claude no tiene acceso a este servidor. Todo lo de producción va SIN COMPROBAR; la fecha de cada dato es la del documento del que sale.

## Qué es
- Web de noticias de E-Contenidos, cliente Pedro Aparicio. **VIP n.º 1**: si cae, urgencia muy grave. Prioridad 999.
- WordPress con el tema JNews, Elementor Pro y ACF PRO; más de 500.000 filas en `wp_posts` (dic-2026). Tiene versión móvil, **AMP** y modo noche: probar las tres.
- Cloudflare delante, plan Free (9-dic).

## Documentos
- Ficha y pasos de mantenimiento: [Ficha y Mantenimiento Específico - PR](https://docs.google.com/document/d/1a3Rqp44obFhFRw1PsjxYMiWDIlBhctUtidgDpwk1Sm4/edit#heading=h.jy735xhxr112) (hardcodeos y lista de pruebas)
- Historial: [Historial web PR parte 2](https://docs.google.com/document/d/1uD6BcJF0Yk4E7A6LxIo-hlcr4ufPfq0VwZEr4zHMXuQ/edit)
- Servidores: [HZ492](https://docs.google.com/document/d/1QnG_C62SGp-3PI6HQ6g-u5HMrmc1woitJFmrVOHJ4cY/edit) y staging, [HZ499](https://docs.google.com/document/d/1vUOxaM31luQRZmC9eXhtAg7JsOFPkOkkH9m5RfZCI6U/edit)
- Mis notas: `~/work/staging-hz499/CLAUDE.md` y `.claude/hechos.md` (apartado «Prod PR»).

## Servidor y acceso
- `pr-prnoticias-hz492`: dedicado de OVH, 2 SSD de 960 GB en espejo (878 GB útiles) y 5,5 TB en disco normal (ficha, 20-ago-2026).
- Disco estable en el 38 %; alerta al **50 %** a propósito, no al 75 (26-nov-2026).
- **Claude no entra** (17-dic). Nada en producción sin Carlos presente. Alias de Carlos: `pr-prnoticias-hz492`.
- z4stack en `/z4/web`, rama `prnoticias.com`. nginx es el contenedor `server`; sus registros, `/z4/web/logs/web/nginx_access.log`.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Cachés
- WP Rocket con Rocket-Nginx y Cloudflare.
- **Redis, desactivado desde el 24-nov**: las noticias nuevas no aparecían y la causa no se ha encontrado. La ficha de Drive lleva una nota que lo dice (24-dic, sugerencia). En staging está activo: staging y producción no son iguales.

## Staging
- `staging-hz499`, VPS de OVH con 4 CPU y 8 GB. Alias `staging-hz499`, `-web` y `-root`. Los contenedores no pueden enviar correo. No es una copia exacta de producción.
- **Contenedores parados desde el 27-dic, 20:15:** solo se encienden para usar la web (con root y firma; órdenes en `~/work/staging-hz499/CLAUDE.md`, regla 8).
- También pasan por él las subidas de copias a Drive de otras webs.

## Formularios, correo y medición
- **Sin comprobar.** Lo que no puede fallar según la ficha: que la publicidad rote (ordenador, móvil y AMP), enviar una noticia, el newsletter, el captcha del acceso y Analytics también en AMP.

## Monitor
- Site24x7: «Prnoticias», «Website - prnoticias.com» y «SSL - prnoticias.com»; aviso al minuto. Caída: `/usr/local/bin/z4-caida-comprobar`.

## Qué no tocar
- Mantenimiento, nunca mientras trabajan los redactores: avisar y esperar confirmación.
- Índice `z4_sitemap` de `wp_posts`: no borrar. Sin él, un robot en los sitemaps tumba la web (8-dic).
- Cloudflare: la regla de límite de los sitemaps no se sustituye; `z4-ua-falso-html-like-gecko` activa; `z4-emergencia-bots-20261212` preparada y desactivada.
- mu-plugins de Z4: `z4-consultas-noticias.php`, `z4-elementor-popup-cache-nowrite.php` y `z4-no-update-slider.php`. No quitarlos sin leer la ficha de Drive.
- WP Responsive Recent Post Slider Pro se queda en la **2.0**: la 2.1 trae una puerta trasera.
- ACF PRO, nunca por debajo de la 6.8.13.1.
- Binlogs a 7 días, en `mysqld-auto.cnf`, que manda sobre `z4stack-mysql.cnf`.
- Redirecciones 301 antiguas (enlaces desde Wikipedia): no perderlas.

## Últimos cambios
- 17-dic: ACF PRO y cajas meta → [historial](https://docs.google.com/document/d/1uD6BcJF0Yk4E7A6LxIo-hlcr4ufPfq0VwZEr4zHMXuQ/edit#heading=h.pbuy6qrg6vmi)
- 14-dic: mu-plugin `z4-consultas-noticias.php` en producción → [historial](https://docs.google.com/document/d/1uD6BcJF0Yk4E7A6LxIo-hlcr4ufPfq0VwZEr4zHMXuQ/edit#heading=h.9xehvrro3t58)
- 12-dic: caída por un robot que pedía noticias antiguas → [historial](https://docs.google.com/document/d/1uD6BcJF0Yk4E7A6LxIo-hlcr4ufPfq0VwZEr4zHMXuQ/edit#heading=h.or2kdj92bwrk)
- 9-dic: índice `z4_sitemap` y regla de Cloudflare → [historial](https://docs.google.com/document/d/1uD6BcJF0Yk4E7A6LxIo-hlcr4ufPfq0VwZEr4zHMXuQ/edit#heading=h.mkn9ldmqad9r)
- 24-nov: Redis desactivado; binlogs que casi llenan el disco.
