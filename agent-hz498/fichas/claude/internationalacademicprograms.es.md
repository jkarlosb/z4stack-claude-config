# Ficha: internationalacademicprograms.es (IAP)
<!-- z4-ficha (lo leen los hooks)
nombres: internationalacademicprograms.es, internationalacademicprograms, IAP, agencia iap
ssh: iap-hz512
-->
Cómo está la web HOY. El historial, los hardcodeos y los pasos de mantenimiento viven en Drive y aquí solo se enlazan. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 24-dic-2026, 17:05 (lectura en el servidor y desde fuera).

## Qué es
- Web de IAP, cliente Borja. **VIP n.º 2**: si cae, urgencia muy grave. Prioridad 870 en Z4 Servers.
- WordPress 7.2 (24-dic), PHP 8.3, MySQL 8.4; unos 33 GB de ficheros y 1,6 GB de base de datos (22-dic). Elementor Pro; tema `hello-theme-child` (24-dic).
- Dirección buena: https://www.internationalacademicprograms.es (sin www redirige con 301; 24-dic). Cloudflare delante, cuenta tech@.

## Documentos
- Historial y «Antes de actualizar»: [IAP - Servicio web y Historial Web (PARTE 2)](https://docs.google.com/document/d/1QVyMo3SV0oLZHTrMxLWB7Hg_LO2zFD-v0-dpEAYMCxw/edit#heading=h.whlnlfqxn1zv)
- Cliente y servicios: [Documentación interna - IAP](https://docs.google.com/document/d/1CooIWetqcOxhaWtxPNU3AzCcdnJWW4LDWjq28OANIrw/edit) (el conector no la abre por tamaño)
- Servidor: [iap-hz512](https://docs.google.com/document/d/14BUy7s-da1uiTXetAY1Ij_fTndtd8YYmvxYl7L0JQkw/edit)
- Mis notas: `~/work/.claude/tarea-iap-migracion.md`, `tarea-iap-leads.md`, `tarea-iap-parches.md` y pendientes → «Migración de IAP a iap-hz512».

## Servidor y acceso
- `iap-hz512` **desde el 22-dic-2026, 21:03** (antes, Dinahosting hz503): VPS-3 de OVH en Estrasburgo, 51.255.174.147, SSH 22512, Ubuntu 26.04.1, 6 CPU, 11 GB de RAM (24-dic).
- Disco: 44 de 96 GB, 46 % (24-dic). Avisos por correo a tech@: disco por encima del 80 % y web por encima de 40 GB (el tope contratado es 45).
- Alias: `iap-hz512` (lectura), `-web` (contenido de WordPress), `-root` (firma corta).
- z4stack en `/z4/web`, rama `internationalacademicprograms.es`, nginx 1.30.9. El servidor solo acepta visitas que llegan por Cloudflare: la IP directa da 403.
- PHP: 12 procesos y 512 MB por petición (24-dic, 02:20).

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».
- Hay una de ficheros hecha a mano el 22-dic, leída entera.
- Además, copia diaria del servidor en OVH, 7 días (Backup Premium).

## Cachés
- WP Rocket y Cloudflare. Tras actualizar, vaciar WP Rocket **e invalidar Cloudflare desde su panel** («Invalidar todo»): el 19-dic no bastó con el plugin.

## Staging
- **Ninguno.** iap.z4st.com caduca el 24-dic-2026 y Carlos lo deja caer; si hace falta uno, se monta en staging-hz499.

## Formularios, correo y medición
- Forminator (el de contacto es el 716) con reCAPTCHA v3. Envío real probado el 23-dic a las 16:35: lead guardado y correo a Carlos y a Borja.
- **Ningún envío de prueba hasta el 28-dic-2026.** Ese día, a las 13:00, se cambia la clave del captcha con Carlos. A Borja le llegan las pruebas: usar tech+testDDMMAA@z4studios.com.
- Pocos leads: ninguno real por formulario desde el 5-dic (22-dic); en estudio.
- GTM-53LSLNGL (24-dic; **GTM-WSTJD84 no es el bueno**), GA4 G-JYR54W37YN, Ads AW-822839822.

## Monitor
- Site24x7, «Agencia IAP»: mira la página de acceso. Caída: `/usr/local/bin/z4-caida-comprobar`.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
- El hosting de Dinahosting sigue intacto como vuelta atrás: no se elimina antes del 7-ene-2027 y con OK final de Carlos.
- Textos y fotos son del cliente. La errata «Guadadalupe», solo si Borja lo pide.
- `xmlrpc.php` está cerrado en nginx salvo para Jetpack: no reabrirlo.
- 479 redirecciones en `conf.d/z4-iap-redirecciones.conf`, **fuera de git**: no perderlas al reconstruir el stack.
- nginx lleva `restart: always` a propósito.
- WP-CLI se queda sin memoria con Elementor: `php -d memory_limit=512M "$(command -v wp)" <orden>`.

## Últimos cambios
- 24-dic: PHP de 2 a 12 procesos y `xmlrpc.php` cerrado, tras la caída de 5 minutos del 23-dic → [historial](https://docs.google.com/document/d/1QVyMo3SV0oLZHTrMxLWB7Hg_LO2zFD-v0-dpEAYMCxw/edit#heading=h.jvlrzebh82su)
- 22-dic: migración de Dinahosting a iap-hz512 → [historial](https://docs.google.com/document/d/1QVyMo3SV0oLZHTrMxLWB7Hg_LO2zFD-v0-dpEAYMCxw/edit#heading=h.s4roic31quyc)
- 19-dic: parche de seguridad, 12 plugins actualizados.
