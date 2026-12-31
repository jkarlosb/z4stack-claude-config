# Ficha: decoflormadrid.es
<!-- z4-ficha (lo leen los hooks)
nombres: decoflormadrid.es, decoflormadrid, decoflor
ssh: decoflormadrid-hz413
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 30-dic-2026, 19:32 (por dentro, con `web-sg-todas`).

## Qué es
- Floristería con tienda WooCommerce (Elementor, Astra). WordPress 7.1.5, PHP 8.2.37 (30-dic).

## Documentos
- [Documentación Interna - Decoflor](https://docs.google.com/document/d/1k26Up6Jho87PpjPIlFLzL7Ggr2sopKIRmTZwWXHmr0Y/edit): notas para el mantenimiento e historial. **Leerlo antes de cambiar nada.**

## Servidor y acceso
- SiteGround Cloud 1 (`c121554`), usuario `u8-cmmusd3vivyb`, web en `~/www/decoflormadrid.es/public_html`. Alias `decoflormadrid-hz413`, principal `web-sg-todas`.

## Antes de actualizar (el detalle, en su documento)
- No entrar en el escritorio con el usuario del cliente «decoflor» (tiene 2FA).
- Checkout Field Editor for WooCommerce se actualiza a mano (versión pro sin renovar).
- Copias, cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups». UpdraftPlus guarda fuera de la web, en `~/z4-updraft-decoflormadrid.es`.

## Cambios de Z4 (30-dic-2026)
- Tareas programadas funcionando desde las 19:17 (paradas desde el 7-abr-2025): se quitó `wp-content/object-cache.php` y las dos tareas de UpdraftPlus.
- Al reanudarse, WP Activity Log borró su registro de más de 6 meses y WordPress vació la papelera (productos 16690 y 17176). Siguen en `~/z4-copias/20261230-cron/decoflormadrid.es/bd.sql.gz`: **no borrar esa copia sin guardar antes el registro.**
- En `wp-content/uploads/astra-addon/`, dos ficheros con el nombre viejo para las páginas en caché; se pueden borrar en el próximo mantenimiento.
- Solid Security avisa también a tech@.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
