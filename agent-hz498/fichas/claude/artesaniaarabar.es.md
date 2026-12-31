# Ficha: artesaniaarabar.es
<!-- z4-ficha (lo leen los hooks)
nombres: artesaniaarabar.es, artesaniaarabar, artesania arabar, arabar
ssh: artesaniaarabal-es-hz479
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 27-dic-2026, 22:59 (por dentro en solo lectura y con `web-sg-todas`, durante la tarea `20261224-0157-caida-corner-salud`).

## Qué es
- Tienda WooCommerce de artículos de piel (WordPress, Elementor, Astra). Stripe (`checkout-plugins-stripe-woo`; avisos por POST a `/wp-json/cpsw/v1/webhook`). Solid Security con la página de acceso oculta (es la URL que vigila Site24x7, monitor «Artesania Arabar»).
- 13 pedidos terminados del 28-nov al 27-dic-2026 (registros).
- PHP 8.2.37 (27-dic).

## Documentos
- Historial propio: **no encontrado en Drive** (buscado el 27-dic por título y texto). Lo de esta web está en el [Historial de SiteGround](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit) (caídas del 21, 24 y 26-dic; freno del 27-dic).
- Copias en Drive: carpeta [artesaniaarabar.es](https://drive.google.com/drive/folders/1-cOzXeiOnrokio_AYyKNAPRb1JGaca2j) de «Backups webs». Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Servidor y acceso
- SiteGround Cloud 1 (`c121554`, IP de salida 34.175.236.67). Usuario del hosting `u30-kg5osrf4zasq`; web en `~/www/artesaniaarabar.es/public_html`, registros en `~/www/artesaniaarabar.es/logs/` (un `.gz` por día, que aparece de madrugada).
- Entrada: principal `web-sg-todas` de la CA, llave `z4-siteground-ca`, alias `artesaniaarabal-es-hz479` (con la errata «arabal»).
- DNS en SiteGround, **sin Cloudflare**: va directa al hosting (27-dic). El antibots de SiteGround corta a agent-hz498 con User-Agent de navegador; con el de curl responde.
- Por encima de su cuota de disco: 9,9 GB (27-dic, Historial de SiteGround).

## Lo que tiene puesto Z4
- **Freno por carga** desde el 27-dic-2026, 22:51 (OK de Carlos): `wp-content/mu-plugins/z4-freno-carga.php`, carpeta `~/www/artesaniaarabar.es/z4-freno/` (huecos y `rechazos.log`). Código: `claude-config/artesaniaarabal-es-hz479/scripts/`. Se quita borrando los dos. Detalle: [Historial de SiteGround, 27 dic](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit?tab=t.0#heading=h.d837k3rit1kw).
- Administradores (30-dic): z4studios (tech@) y z4studios_dd (design@); yago, retirado. Solid avisa a los dos → [Historial de SiteGround, 30 dic](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit?tab=t.0#heading=h.10ugoo3q3lhm)

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
- Purga su caché de SiteGround sin parar desde el 20-dic: se mira en su próximo mantenimiento (Carlos, 22-dic).
