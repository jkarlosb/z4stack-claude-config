# Ficha: cornersalud.com
<!-- z4-ficha (lo leen los hooks)
nombres: cornersalud.com, corner salud, cornersalud
ssh: pr-cornersalud-hz446
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 30-dic-2026, 17:19 (por dentro y con Chromium); privacidad, 31-dic, 17:48. Primera versión: no recoge todo el historial.

## Qué es
- **Web VIP** (Lucas Aparicio, E-Contenidos Salud). Clínica de medicina hiperbárica: WordPress, Elementor, JNews y WooCommerce (reservas; pago por transferencia, tarjeta, Bizum y PayPal).

## Documentos
- [Historial y «Antes de actualizar»](https://docs.google.com/document/d/1Nbblg1buw6fbs2vwQQaQq10bfSStGzyFDeP20XPy0KI/edit?tab=t.0) · caídas compartidas, en el [Historial de SiteGround](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit)

## Servidor y acceso
- SiteGround Cloud 1 (`c121554.sgvps.net`, 34.175.236.67), `~/www/cornersalud.com/public_html`; staging en `~/www/staging2.cornersalud.com`. Entrada: `web-cornersalud` o `web-sg-todas`, llave `z4-siteground-ca`. Sin `/dev/fd` (no vale `<( )` en bash).

## Cómo está
- Essential Addons 6.8.15 desde el 30-dic (antes 6.6.2); copia en `~/z4-copias/20261230-essential-addons/`, borrar hacia el 30-ene-2027.
- Retirados de la parte pública el 30-dic, sin borrar: `Search-Replace-DB` y `wp-config-backup.php` → `~/z4-copias/20261230-retirado-de-publico/`.
- Política de privacidad (página 3467): **publicada el 31-dic-2026, 15:08** por decisión de Nuria («A) sí, publícala tal como estaba», tema [id: 1584]); estaba en borrador desde el 16-oct. Da 200 y se ve bien (Chromium). Deshacer: `wp post update 3467 --post_status=draft`. A la vista, por si el cliente quiere cambiarlo: el título que se lee en la página dice «Políticia de privacidad».
  - **Pestaña sin «Z4» desde el 31-dic, 17:47** (lo pidió Nuria): «Política de Privacidad - Corner Salud». Con el mismo cambio quedó bien la dirección canónica, que apuntaba a `?page_id=3467`. Comprobado con `z4-web-revisa.py`. Copia: `~/z4-copias/20261231-titulo-privacidad/`. Deshacer: `wp post update 3467 --post_title='Z4 Política de Privacidad'`.
  - El contenido se escribe por WP-CLI con los plugins cargados (sin `--skip-plugins`): si no, Yoast no se entera. Aquí funciona.
  - Nuria, 31-dic, 16:13: no se avisa al cliente.
- Por actualizar (graves sin 🔴): Advanced Ads, Elementor Pro, Go Live Update Urls, WooCommerce, WP Activity Log y WP Rocket. **Fecha: lunes 4-ene-2027 por la mañana, con firma de Carlos ese día (Carlos, 2-ene).**
- Solid avisa a tech@ (30-dic). `wp-config.php` y `.htaccess` cambian de fecha varias veces al día con el mismo tamaño: lo hace Solid (deducido).
- `wp-content/ajax-handler.php` es de Advanced Ads Tracking, no un intruso.
- Medición: G-C44WRPKJCY y GTM-TXKQ3FT.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos. El contenido es del cliente.
