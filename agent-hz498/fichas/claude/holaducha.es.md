# Ficha: holaducha.es
<!-- z4-ficha (lo leen los hooks)
nombres: holaducha.es, holaducha.com, holaducha, hola ducha
ssh: holaducha-es-hz456
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 30-dic-2026, 21:37 (por dentro, antes y después de los cambios de esa noche).

## Qué es
- Web de empresa en WordPress (Elementor Pro, tema con plantillas de Astra). Con mantenimiento. holaducha.com redirige a la .es (documento, 2022).
- WordPress 6.9.12 desde el 23-nov-2026; SiteGround aplica los parches de su rama. PHP 8.2.37 (30-dic).

## Documentos
- [Servicio Web - Hola Ducha](https://docs.google.com/document/d/1N9vF0TO51-ChfKXEU2eQ64i1fOE0r4XdxgNODBIUkIw/edit): historial y correo. Último mantenimiento apuntado: el de Maka con capturas del 9-dic-2025.

## Servidor y acceso
- SiteGround Cloud 1 (`c121554`), usuario `u18-hwhbzrxvt7qo`, web en `~/www/holaducha.es/public_html`. **Solo admite el certificado `web-holaducha`**, no `web-sg-todas`; llave `z4-siteground-ca`.
- Copias, cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Cómo está (30-dic)
- **Tareas programadas en marcha desde el 30-dic, 21:36** (paradas desde el 9-jun-2025 por `wp-content/object-cache.php` sobrante, movido fuera). Copia y vuelta atrás: `~/z4-copias/20261230-cron/holaducha.es/` en el hosting.
- Administradores: tech@ y design@. alain@ (7) y alejandro@ (6), sin rol desde el 30-dic, no borradas (46 y 21 entradas).
- `wp-config-backup.php` (2023), fuera de la carpeta pública: `~/z4-copias/20261230-retirado-de-publico/holaducha.es/`. `wp-config-docker.php` sigue ahí: es la plantilla de Docker, sin claves escritas.
- **Informe semanal de WP Activity Log:** desde el 31-dic, 01:25, sale de no-reply@ (antes lo rechazaba el servidor de correo). Prueba enviada a tech@ sin error; falta confirmar que llegó. Próximo, noche del 3 al 4-ene. Los formularios envían como no-reply@holaducha.es y no les afecta; último envío, 14-dic-2026.
- 19 plugins con actualización pendiente (30-dic).
- La caché de SiteGround puede enseñar páginas de hace semanas: para mirar algo desde fuera, añadir `?z4=<número>`.
- Captcha v3 en los formularios y en el acceso; etiqueta GTM-TJWJRSW (dic-2025).

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
