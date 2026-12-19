# Tarea: IAP parches - fallos explotables sin login (parchear ya en Dinahosting)

Chat: «IAP parches - fallos explotables sin login · 78975076», https://claude.ai/code/session_01RiKWLkhjMcnV8wsNVnAtNF (`claude --resume 78975076-50ab-5c75-8764-bbe0cbac0f4a`). Creado: 19-dic-2026, 19:25. Fichero de tarea del piloto «una tarea = un chat = un fichero de tarea» (`.claude/tarea-forma-de-trabajar.md`): se relee entero después de cada compactación. Último «Qué necesito de ti» usado: [9].

## Origen
Pendientes → «Avisos de Solid Security → Telegram → parches con OK de Carlos», «Siguiente paso» (2). Sesiones anteriores: «Configurar alertas de seguridad Solid» (https://claude.ai/code/session_01RiKWLmn64z5eos7A9fidmL) y «Alertas seguridad Solid y parches» (971cf3cd).

## Objetivo
Cerrar los fallos de IAP (www.internationalacademicprograms.es, web VIP) explotables sin login, actualizando los plugins en el hosting actual de Dinahosting (`iap-internationalacademicprograms-hz503`), sin esperar a la migración a `iap-hz512`.

## Alcance
- Dentro: comprobar antes si hay señales de intrusión (administradores nuevos, `.php` en `uploads`); acceso de Claude por SSH a Dinahosting (opción (b) de Carlos, 18-dic); copia antes de tocar; actualizar uno a uno los plugins con fallos sin login (Forminator, Enable Media Replace, Elementor Pro ≤ 4.2.1 y los que salgan del escaneo); comprobar la web y el camino del lead antes y después; documentar.
- Fuera (siguen en pendientes): el vigía `z4-solid-vigia`, la regla de tech@ en la consola, los otros ~85 avisos no críticos de Solid, la migración a `iap-hz512` (A.4/A.5).

## Aprobado por Carlos
- 18-dic-2026: opción (b), acceso SSH de Claude a Dinahosting; actualizo yo como piloto, **con su OK paso a paso**. Los OK de las actualizaciones, solo de Carlos.
- 19-dic-2026, 19:25: parchear ya en Dinahosting, sin esperar a la migración (mensaje de arranque de este chat).

## Datos de partida (sin volver a comprobar hoy)
- 11-dic: la portada servía `elementor-pro` y `elementor` `?ver=4.2.1`; `readme.txt` daban 403. Informe de Solid «Vulnerable Software» con 90 problemas (a tech@, 11:25 y 23:25).
- 18-dic: caída por bucle de `admin-ajax` (`action=get_attachment_comments`), regla de WAF «z4 IAP 18-dic bucle admin-ajax». Sin comprobar si tiene que ver con algún plugin de la lista.
- Procedimiento de parche: borrador sin probar en el bloque de pendientes; al protocolo, solo tras probarlo una vez de verdad.

## Acceso (ya montado el 18-dic, no hace falta alta)
- CA del Mac y de la YubiKey en `~/.ssh/authorized_keys` de `internationalacademicprograms` (hl1483.dinaserver.com), principal `web-iap-dinahosting`, solo desde hz498 y hz511 (Z4 Servers, fila hz503). Huella del host `SHA256:/eMbAwhcyPlDaeB2FAEV8JuKjej/1bH2fVWWQNSJ55s` (cuadra con Z4 Servers).
- Carlos firma: `z4-firma web-iap-dinahosting +2h ~/.ssh/z4-ca-mac/llaves/z4-siteground-ca.pub "<tarea>"`; el certificado va a `iap-hz512/20261219-1925-iap-parches-solid/web-cert.pub`. Entrar: `ssh -F ~/work/iap-hz512/20261219-1925-iap-parches-solid/ssh_config iap-dina`.
- wp-cli: `cd ~/www; /usr/local/bin/php83 -d memory_limit=512M /usr/local/bin/wp …` (el `php` del SSH es 7.0 y falla).
- El SSH del panel lo activó Carlos el 19-dic, ~19:27. **Al terminar, desactivarlo** (Carlos o Nuria).

## Leído (19-dic)
- Ficha interna (secciones de mantenimiento) e historial PARTE 2 entero, con «[IMPORTANTE] Antes de actualizar»: no actualizar tema Unisco ni plugin Unisco-pro (snippet que lo impide); formularios Forminator con reCAPTCHA v3; prueba de formulario dejando a Borja, tech@ en CCO y `tech+testDDMMAA@z4studios.com`; etiquetas GTM-53LSLNGL (no GTM-WSTJD84), G-JYR54W37YN, AW-822839822; capturas: Home, Contacto, USA Internados, Blog de viajes (Hawái), contacto duplicada; `WP_AUTO_UPDATE_CORE` 'mine'; copias: Dinahosting diaria y ManageWP diaria.
- 3-dic (WP Rocket): un solo administrador (z4studios, 18-jul-2025), core y 20 de 26 plugins idénticos a wordpress.org, sin PHP raros en uploads (solo index.php de Solid, Forminator y Smush), mu-plugins solo `0-worker.php` (ManageWP). Base para comparar ahora.
- Protocolo de Maka (el de IAP, que no es z4stack): pasos de Dinahosting (activar SSH, `php -d memory_limit=512M`, desactivar SSH al final), capturas antes y después, Solid y Salud del sitio, formularios, GA4/GTM, ManageWP «Antes/Después del mantenimiento».
- Índice General: protocolos de mantenimiento enlazados (general antiguo 1bPtQ…, z4stack 1VPyl…, Maka 1neZW…).

## Hecho
- 19:25: este fichero. 19:28: carpeta `iap-hz512/20261219-1925-iap-parches-solid/` con `ssh_config` y `known_hosts` del 18-dic.

## Fase 1 (19-dic, 19:30-19:39, solo lectura; salidas en la carpeta de la tarea, `f1-*.log`)
- Certificado firmado 19:28, válido hasta 21:29 (Key ID «web-iap-dinahosting 20261219-1929…»). Entrada probada 19:30.
- WordPress 7.2 (al día; core actualizado solo el 9-dic 01:10, con el tema por defecto Ipsum). Tema activo hello-theme-child (padre hello-elementor 3.4.9 → 3.5.2). **Ya no hay Unisco** («Antes de actualizar» está anticuado ahí y en W3 Total Cache).
- **Sin señales de intrusión:** un solo administrador (z4studios, 18-jul-2025); 4 editores; nadie dado de alta desde el 1-nov; en `uploads` solo `index.php` y `.htaccess` de Forminator, Smush y Solid; `mu-plugins` solo `0-worker.php`; `core verify-checksums` OK; 20 de 26 plugins idénticos a wordpress.org (los 6 de pago no se pueden comprobar); PHP cambiados desde el 4-dic: solo el core y el tema Ipsum (9-dic). Escáneres pidiendo `.php` en uploads el 17 y 19-dic → 429/403. No cubre: plugins de pago, BD (contenido inyectado), log de Apache antes del 15-dic.
- **Escaneo de Solid de hoy (10:25, `itsec_logs`):** 95 avisos en 12 plugins; sin login: Forminator 21, Rank Math 3, EMR 1, Smush 1, Reviews 1. Las versiones disponibles los corrigen todos (`f1-solid-versiones.txt`).
- Leads (Forminator, form 716): ~12/mes (oct 20, nov 12); en diciembre 3 (3, 5 y 18-dic; el 18 es la prueba de Carlos). 13 días sin lead real: dato, sin conclusión.
- BD 2 GB; plugins 448 MB; mysqldump disponible.
- Capturas «antes» (escritorio y móvil) de 7 páginas en `capturas/antes/01-07` (portada, contacto, EEUU internados, blog de viajes, Hawái, New Hampshire con carrusel, 404).

## Plan por lotes (propuesto a Carlos el 19-dic, 19:40)
0. Copia: BD (`--single-transaction --quick`, gz) y tgz de `plugins` y `themes` en `~/z4-parches-20261219/` (fuera de `www`).
1. Forminator 1.56.0 → 1.59.0 y Honeypot for Forminator 0.2.2 → 0.3.1; prueba de formulario.
2. Enable Media Replace 4.2.2 → 5.0.1.
3. Rank Math 1.0.275 → 1.0.285, Smush 4.2.0 → 4.4.1, Go Live Update URLs 7.0.8 → 7.1.1, WP Rocket 3.24.3 → 3.24.4.
4. Photo Gallery 1.8.42 → 1.8.52, Reviews 13.3.1 → 15.2, Jetpack 16.0.2 → 16.5.
5. Elementor y Elementor Pro 4.2.1 → 4.4.3 (antes, changelog).
- Fuera: creame-whatsapp-me (inactivo, vulnerable; borrarlo necesita OK), ACF Pro, Akismet, Cloudflare, Cookiebot (inactivo), WP Mail SMTP, wordpress-importer y hello-elementor (sin avisos: al mantenimiento bimensual).

## Decisiones de Carlos (qn2, 19-dic, ~19:49)
- OK a los lotes 0 y 1. La prueba del formulario la hace él. Elementor (lote 5): directo con copia, sin staging. Los lotes 2 a 5 necesitan su OK, cada uno.

## Hecho (fase 2)
- 19:50-19:51 **Lote 0:** `~/z4-parches-20261219/` (700) en el hosting: `bd-antes-20261219.sql.gz` (272.739.218 B, md5 41075b30…, gzip OK, «Dump completed») y `plugins-themes-antes-20261219.tgz` (135.911.793 B, md5 14f60b6c…, 25.981 entradas = las del disco). **Borrar al terminar** (con OK).
- 19:51:36-19:51:57 **Lote 1:** Forminator 1.56.0 → 1.59.0 y Honeypot 0.2.2 → 0.3.1; WP Rocket vaciada; portada y contacto 200; sin errores de PHP nuevos en `apache.error.log`; capturas `capturas/l1/01-02` iguales a las de antes (formulario visible). Deshacer: `cd ~/www/wp-content/plugins && rm -rf forminator honeypot-for-forminator-form && tar xzf ~/z4-parches-20261219/plugins-themes-antes-20261219.tgz --strip-components=1 plugins/forminator plugins/honeypot-for-forminator-form`.

- 20:06 **Prueba del formulario (Carlos):** entrada 388 en la BD (form 716, 20:06:17) y correo «Nueva entrada del formulario #388» recibido (captura de Carlos en el chat; va a Borja, como dice «Antes de actualizar»). GA4/GTM sin comprobar.
- 20:07:37 **Lote 2 (OK de Carlos, qn3):** Enable Media Replace 4.2.2 → 5.0.1; WP Rocket vaciada; portada y contacto 200, login 302 (normal, Solid); sin errores nuevos. Deshacer: como el lote 1, con `plugins/enable-media-replace`.

- 20:10:42-20:11:30 **Lote 3 (OK de Carlos, qn4 «7. OK»; ambiguo entre «lote 3» y «lotes 3 y 4»: hecho solo el 3, lo más prudente):** Rank Math 1.0.275 → 1.0.285, Smush 4.2.0 → 4.4.1, Go Live Update URLs 7.0.8 → 7.1.1, WP Rocket 3.24.3 → 3.24.4, uno a uno; tras cada uno, portada y contacto 200 y sin errores de PHP. Cachés vaciadas; Cloudflare vuelve a dar HIT y la marca de WP Rocket 3.24.4. Rank Math: title, robots y canonical bien; schema en portada, contacto y Hawái. `/pais/eeuu/internados/` (post 614, tipo `pais`) sin schema por configuración (`pt_pais_default_rich_snippet=off`), no por la actualización.

- 20:13-20:27 **Lote 4 (OK de Carlos, qn5):** Photo Gallery 1.8.42 → 1.8.52 (20:13), Reviews 13.3.1 → 15.2 (20:18), Jetpack 16.0.2 → 16.5 (20:22); tras cada uno, cachés vaciadas, sin errores de PHP y capturas de las 7 páginas (`capturas/l4a`, `l4b`, `l4c`; script en el scratchpad `capturas.sh`). Alturas iguales salvo Hawái (+355 px) y New Hampshire (+454 px): comparado lado a lado, antes faltaban fotos de la galería (errores de red QUIC/HTTP2 en la captura de antes) y ahora cargan todas. Widget de reseñas presente en la portada. Carrusel: `carousel_display_comments=0` y la página da `"display_comments":"0"` (arreglo del 18-dic intacto).
- 20:2x Preparación del lote 5 (solo lectura): changelog de Elementor 4.2.2-4.4.3 sin cambios incompatibles anunciados (4.3.0 quita la sección «WordPress» del panel de widgets del editor; 4.4.0 trae «Agent Ready», cuyos fallos de 4.4.2/4.4.3 son «cuando está activado»). Licencia de Elementor Pro activa hasta el **28-ene-2027** (clave guardada, sin mostrarla).

- 20:32-20:34 **Lote 5 (OK de Carlos, qn6):** Elementor 4.2.1 → 4.4.3 (20:32:41) y Elementor Pro 4.2.1 → 4.4.3 (20:32:51); `wp elementor update db` y `wp elementor-pro update db` (BD en 4.4.3), `flush_css`, WP Rocket vaciada. **Un fatal a las 20:32:56** (clase `Template_Shortcode_Utils` no encontrada) en peticiones de la precarga de WP Rocket desde el propio servidor mientras se copiaban los ficheros de Pro: 3 páginas dieron 500/503 en ese segundo; la clase existe en 4.4.3, esas páginas dan 200 y no hay más fatales desde entonces.
- 20:34-20:40 Capturas `capturas/l5`: (a) en móvil, portada, contacto e internados +283 px: **ahora se ve en móvil el carrusel de reseñas de Google del pie** (plantilla Elementor 73338 por shortcode); antes no se veía en ninguna. En escritorio sigue sin verse (en el DOM de escritorio no aparece `.ti-widget`, aunque el HTML lo trae). Sin aclarar. (b) Hawái y New Hampshire: 404 a `elementor-pro/…/webpack-pro.runtime.min.js?ver=4.2.1` y a un CSS minificado viejo: **Cloudflare (APO, `cf-cache-status: HIT`) sirve HTML de las 19:58, de antes de los lotes 3-5**; el origen ya da HTML nuevo (WP Rocket regenerado a las 20:36). WP Rocket no purga Cloudflare (`do_cloudflare=0`); lo purga el plugin de Cloudflare. El token de Claude del 18-dic no tiene permiso de purga.

- 20:3x Carlos: editor de Elementor probado, funciona (qn7, 12).
- 20:43:12 y 20:48:37 **Purga de Cloudflare con el plugin de Cloudflare** (`\CF\WordPress\Hooks::purgeCacheEverything()`, OK de Carlos qn7 «Hazlo tú»): devuelve NULL, sin forma de saber si la API aceptó. Tras las dos, Cloudflare sigue sirviendo a ratos HTML viejo (20:07-20:12, con `webpack-pro.runtime.min.js?ver=4.2.1` y `jetpack/16.0.2`): contacto escritorio (`cf-apo-via: tcache`, HIT) y blog de viajes escritorio (`origin,miss`). El origen (por 127.0.0.1 y por 82.98.171.236, con y sin gzip) da HTML nuevo (WP Rocket 3.24.4, ficheros de 20:34-20:35, sin 4.2.1). Conclusión: la copia vieja está en Cloudflare (APO/tiered cache) y la purga del plugin no la ha quitado, o no del todo. Además, `swiper.js` de Jetpack dio 503 en Hawái y New Hampshire en la tanda `l5b` (2 x 503 en el log a las 20:4x; el fichero existe).

- 20:51 Carlos «Invalidar todo» en el panel de Cloudflare (captura: invalida, no borra; «el contenido obsoleto aún puede servirse según la configuración»). 20:52: 24 peticiones (6 páginas × 2 × escritorio/móvil) sin HTML viejo. Capturas `capturas/l5c`: errores de consola iguales que antes salvo `swiper.js` de Jetpack 503 en Hawái y New Hampshire, que **no llega al servidor** (en su log todas dan 200; desde fuera, 200): lo da una capa anterior (Cloudflare o el filtro de Dinahosting) con las ráfagas; antes del parche esas páginas ya tenían fallos de red parecidos. Sin resolver; no parece del parche.
- **Reseñas de Google del pie (plantilla Elementor 73338, shortcode `z4_show_template` del tema hijo, con `exclude` por ID):** desde el lote 5 se pintan (+254 px escritorio, +283 móvil en portada, contacto e internados de EEUU); antes del parche no se veían en ninguna. La plantilla sale una vez por página (portada, contacto, /pais/eeuu/internados/, /pais/canada/internados/) y ninguna en el blog de viajes: la estructura no cambió. Según el historial antiguo, Nuria las puso en el pie el 22-oct-2025 (y vio que en móvil no salían: «es la caché») y el 27-oct-2025 se ocultaron en páginas de países con el shortcode de Carlos («más arriba»). Para que Nuria revise si se ven donde deben.
- 20:57 **Comprobación final:** versiones al día en los 12 plugins parcheados; sin errores de PHP ni 5xx del servidor desde 20:34; un solo administrador. **Escaneo de Solid (wp itsec site-scanner scan) a las 20:57: de 95 avisos en 12 plugins a 2 en 1: `creame-whatsapp-me` (inactivo).** Copia `~/z4-parches-20261219/` = 390 MB.

## Decisiones de Carlos (qn9, 19-dic, ~21:09)
- 14 OK: `creame-whatsapp-me` borrado a las 21:10:04-21:10:19 (`wp plugin delete`; estaba en el `.tgz`, 115 entradas). Portada y contacto 200, sin errores en `apache.error.log` desde 21:10. **Escaneo de Solid de las 21:10:49: «Clean», 0 vulnerabilidades** (`solid-scan-final2-*.log`). Deshacer: `tar xzf … plugins/creame-whatsapp-me` (como el lote 1).
- 15 OK: Carlos desactiva el SSH en el panel (avisado a las 21:1x; certificado hasta 21:29).
- 16: Carlos pregunta si dejar siempre las copias 30 días. **Choca con el global (O): «Copias de seguridad: en Drive; en el hosting, solo las webs. En el servidor, como mucho una o varias copias de BD que ocupen poco.»** Preguntado (qn10). Mientras, la copia sigue en el hosting (lo más prudente: no borrar).
- 17: decírselo a Aida por Telegram (GA4/GTM del lead 388) y apuntar en pendientes dar acceso a GA4 a Claude «con reglas en skill, etc., todo bien hecho».
- 18: pasar a Nuria la revisión de las reseñas y enseñar a Carlos las capturas antes/después: `capturas/resenas/01-03` (escritorio). **Corrección:** en la portada las reseñas no están en el pie sino debajo de las 4 tarjetas («Programas a medida…»); en contacto y país, encima de «Aparecemos en los medios». Antes del parche, en esa franja gris solo salía el texto «5.0 sobre 5 estrellas en Google», sin las reseñas.
- 21:13-21:16: entrada del 19-dic en el [historial de IAP](https://docs.google.com/document/d/1QVyMo3SV0oLZHTrMxLWB7Hg_LO2zFD-v0-dpEAYMCxw/edit?tab=t.0#heading=h.qt3x2m90ser4) (sugerencia, con las 3 capturas de las reseñas; PNG de Drive a la papelera) y «Update» en «[IMPORTANTE] Antes de actualizar» (Unisco y W3 Total Cache anticuados; invalidar Cloudflare APO desde el panel).
- 21:17: tema de Telegram «IAP · parche de seguridad (19-dic) [id: 871]», ficha `/srv/z4-bandeja/20261219-2117-iap-parche-seguridad.md` (dueña: esta sesión); aviso enviado (mensaje 873) a @aydoka7 (GA4/GTM del lead 388) y @ndiaz (reseñas). Captura de la portada pedida a Zentralita.
- Pendientes: bloques «Acceso de Claude a GA4 y GTM de IAP» y «Copias de antes de un parche: ¿30 días y dónde?».
- qn10 (19-dic): copia, 30 días en el hosting como excepción (opción B); borrar el 18-ene-2027 (pendientes).
- 21:25 (19-dic): Carlos ha cerrado el SSH de Dinahosting. Quedan: Aida (GA4/GTM) y Nuria (reseñas) en el tema 871; borrar la copia el 18-ene-2027.

## Siguiente paso exacto
1. Compactar (356k a las 20:5x).
2. Documentar en el [historial de IAP](https://docs.google.com/document/d/1QVyMo3SV0oLZHTrMxLWB7Hg_LO2zFD-v0-dpEAYMCxw/edit) como sugerencia (entrada del 19-dic con resumen sin tecnicismos, detalle, cómo deshacer, pendientes y «Resumen»; skill `z4-google-docs`); sugerencia en «[IMPORTANTE] Antes de actualizar» (Unisco y W3 Total Cache, anticuados; Cloudflare APO hay que purgarlo aparte tras actualizar). Línea en el doc de iap-hz512 y, si procede, en pendientes → bloque de Solid.
3. Pendientes del bloque de Solid: marcar el (2) hecho.
4. Quedan con Carlos: desactivar SSH en el panel; OK a borrar `creame-whatsapp-me`; OK a borrar la copia del hosting (propuesta: el 26-dic); GA4/GTM del lead 388; Nuria revisa las reseñas; vigilar leads (13 días sin uno real); `swiper.js` 503.

## Esperando a Carlos
- [9] Qué necesito de ti (19-dic, 20:58, hora de la respuesta): SSH, borrar whatsapp, borrar copia, GA4, reseñas.
