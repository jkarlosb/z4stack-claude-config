# Ficha: yesosrubio.myz4.com (Z4 Cubicaje)
<!-- z4-ficha (lo leen los hooks)
nombres: yesosrubio.myz4.com, cubicaje, z4 cubicaje
ssh: z4-cubicaje-yesosrubio-myz4-com-hz506
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 27-dic-2026, 20:46 (documentación, desde fuera y por dentro en solo lectura).

## Qué es
- WordPress de Z4 con el plugin propio «Z4 Cubicaje y Rutas», hecho para Yesos Rubio (gestión de procesos del Kit Digital). La web es de Z4, no del cliente; idea de cobrarla al mes (Carlos, 16-mar-2026); no pagan nada por ella y ya no son clientes (Nuria, 28-dic-2026). Prioridad 450 en Z4 Servers. Si el cliente no la paga al mes, se quita (Carlos, 29-dic; tema de Telegram 1491).
- La parte pública, en mantenimiento a propósito desde el 18-mar-2026.

- **Sin usar (27-dic):** 0 pedidos, 0 rutas y 0 vehículos; los contadores de pedidos y rutas siguen en 1. Desde junio, solo 3 entradas al panel, todas el 22-sep-2026 (z4studios y yesosrubio, con 2 minutos de diferencia).
- Solid Security reescribe `wp-config.php` y `.htaccess` tras su escaneo diario: esa fecha nueva no es un acceso raro. Avisa de software vulnerable (27-dic, sin mirar cuál).
- WordPress 7.2, PHP 8.2.37; 682 MB de web y 21 MB de base de datos.

## Documentos
- [Servicio Web - Yesos Rubio](https://docs.google.com/document/d/1PQxdpooRMXxxy3ZDrWOTh26rbugXy29_WRPmaDgv3_0/edit) («Gestión de Procesos») · [Docu interna del plugin](https://docs.google.com/document/d/1cyFyEYmWF7q_oGVfhfo07zNbMpWEBx6wA12Bfp6OkW8/edit)

## Servidor y acceso
- SiteGround Cloud 2 (`c1102582.sgvps.net`, 34.175.84.82). Se vacía antes del 23-ene-2027: `~/work/.claude/tarea-siteground-cloud2.md`.
- Entrada: principal `web-sg-todas` de la CA, llave `z4-siteground-ca`. DNS en Cloudflare (27-dic).

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Qué no tocar
- Nunca acceso de administrador al cliente. Lleva una clave de la API de Google Maps: no mostrarla.
