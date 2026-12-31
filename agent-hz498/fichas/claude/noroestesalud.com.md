# Ficha: noroestesalud.com
<!-- z4-ficha (lo leen los hooks)
nombres: noroestesalud.com, noroestesalud, noroeste salud, dlasrozas.com, dlasrozas
ssh: pr-dlasrozas-hz437
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 30-dic-2026, 19:32 (por dentro, con `web-sg-todas`).

## Qué es
- Periódico local en WordPress (Elementor, JNews, tema propio `z4studios-theme`). Cliente: E-Contenidos SL (Pedro Aparicio). No es VIP, pero lo que pidan Pedro o Lucas es prioritario (global, O).
- WordPress 6.9.12 (30-dic; antes, 6.9), PHP 8.2.37. Último mantenimiento: 29-dic-2025 (Maka).

## Documentos
- Historial y «ANTES DE ACTUALIZAR»: [EC parte 1](https://docs.google.com/document/d/1xqxar3G_7XuGCvobxpn5U7JBUu7KJaZaT4PVoxu3uDk/edit), «Proyecto Noroestesalud (antiguo dlasrozas)». Es gigante: se lee con `z4-gdocs-gigante.py`.
- Lo del 30-dic: [Historial de SiteGround, 30 dic](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit?tab=t.0#heading=h.10ugoo3q3lhm).

## Servidor y acceso
- SiteGround Cloud 1 (`c121554`), usuario `u13-lazm1akwvdem`, web en `~/www/noroestesalud.com/public_html`. Alias `pr-dlasrozas-hz437`, principal `web-sg-todas`.
- El botón «WordPress» del panel de SiteGround entra con un administrador cualquiera: en el registro puede salir otra persona (27-jul-2026: era Maka y ponía «jmb»).

## Antes de actualizar (el detalle, en el historial)
- Cámara de la DGT en la portada, debajo de «¿Subes o bajas?»: cron de SiteGround cada 3 minutos y shortcode `dgtcam`.
- JNews: la licencia es de un solo sitio; mirar quién la tiene antes de actualizar el tema.
- Copias, cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Cambios de Z4 (30-dic-2026)
- `z4studios-theme/functions.php:434`: comprueba que Advanced Ads tiene el método antes de usarlo; sin eso, el escritorio daba un error que cortaba la página. Probado el filtro, no entrando con un usuario: en el próximo mantenimiento, mirar si el JavaScript del escritorio ya funciona.
- Tareas programadas funcionando desde las 19:17 (paradas desde mar-2025): se quitó `wp-content/object-cache.php`, que sobraba. Mirarlas: `claude-config/scripts/z4-web-cron-mira.php`.
- Copias en el hosting: `~/z4-copias/20261230-wp-6912/`, `20261230-cron/` y `20261230-functions/`.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
