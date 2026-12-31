# Ficha: yesosrubio.com
<!-- z4-ficha (lo leen los hooks)
nombres: yesosrubio.com, yesosrubio, yesos rubio
ssh: z4-yesosrubio-com-hz507
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 27-dic-2026, 20:46 (documentación, desde fuera y por dentro en solo lectura).

## Qué es
- Web de Yesos Rubio (contacto: María José). WordPress con Elementor y WooCommerce. Kit Digital: sitio web, comercio electrónico y gestión de procesos.
- Z4 Servers la da como «YA NO ES CLIENTE», pero hay trabajo hasta el 17-sept-2026 en su historial. **Confirmado por Nuria (28-dic, tema 1454): ya no es cliente; el Kit Digital está cobrado entero.** El hosting sigue siendo nuestro y no se les cobra; en Z4 Servers consta como suyo. Desde el 29-dic, Aida y Nuria hablan con el cliente: que lo pague o se la lleve (tema de Telegram 1491).

- En uso (27-dic): unas 650-870 visitas al mes de abril a noviembre; 67 envíos del formulario desde el 1-sep, 57 con enlaces o cirílico (parecen spam); los avisos salen a direcciones de yesosrubio.com y alguno a z4studios.com. Sin pedidos de WooCommerce. Última entrada guardada del usuario del cliente: 22-sep-2026 (mínimo: puede haber otras).
- WordPress 7.2, PHP 8.2.37; 984 MB de web y 177 MB de base de datos.

## Documentos
- Historial: [Servicio Web - Yesos Rubio (María José)](https://docs.google.com/document/d/1PQxdpooRMXxxy3ZDrWOTh26rbugXy29_WRPmaDgv3_0/edit)
- Hosting: [Siteground](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit)

## Servidor y acceso
- SiteGround Cloud 2 (`c1102582.sgvps.net`, 34.175.84.82), desde el 3-mar-2026 (antes, hosting del cliente en CDMON). Se vacía antes del 23-ene-2027: `~/work/.claude/tarea-siteground-cloud2.md`.
- Entrada: principal `web-sg-todas` de la CA, llave `z4-siteground-ca`.
- DNS en Cloudflare, cuenta `tech@` (Carlos, 29-dic); correo en Google (27-dic). `www` apunta directo a 34.175.84.82, sin Cloudflare.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
