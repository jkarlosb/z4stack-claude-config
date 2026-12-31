# Ficha: clubagencias.com
<!-- z4-ficha (lo leen los hooks)
nombres: clubagencias.com, clubagencias, club agencias, xpramerican.com
ssh: z4-clubagencias-com-hz510
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 27-dic-2026, 20:46 (documentación, desde fuera y por dentro en solo lectura).

## Qué es
- Directorio de agencias de E-Contenidos (Pedro y Lucas Aparicio: lo que pidan es prioritario). Antes, xpramerican.com. Al público enseña «Web en mantenimiento» (27-dic): aún no se ha lanzado.

## Documentos
- [Proyecto clubagencias.com](https://docs.google.com/document/d/19pD4ZxUVOobIg2esIsU5ZVFtWZd5rrJvRFn0vwIg-1U/edit) (historial)

## Servidor y acceso
- SiteGround Cloud 2 (`c1102582.sgvps.net`, 34.175.84.82). Pasa al Cloud 1 antes del 23-ene-2027: `~/work/.claude/tarea-siteground-cloud2.md`.
- Entrada: principal `web-sg-todas` de la CA, llave `z4-siteground-ca`. Correo en IONOS.

- WordPress 7.2, PHP 8.3.38; 1,3 GB de web y 660 MB de base de datos (27-dic). DNS en Cloudflare.
- **El cliente entra:** última sesión del usuario «Pedro», 22-dic-2026, 09:21.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
- Essential Addons for Elementor lleva un cambio a mano (hardcodeo, 29-oct-2026): no actualizarlo sin rehacerlo.
- reCAPTCHA v3 de Solid Security: la clave tiene que admitir el dominio. El usuario de Lucas va sin 2FA, a petición suya.
