# Tarea: avisos de Solid Security - vigía, parches de lo grave y regla de mantenimientos

Chat: «Avisos Solid - Correos de software vulnerable y parches · 026a0a77», https://claude.ai/code/session_01RiKWLo3v6x4cg7QkfVS3j4, `claude --resume 026a0a77-26b1-5a9d-8b99-ac80333e6a2a`. Abierto el 30-dic-2026, 03:10.
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar. Última lista: [11]; la siguiente es [12]. Última letra de bloque: AB; el siguiente bloque es AC y las letras ya no vuelven a A en este chat (regla del 30-dic-2026).
Detalle anterior: `pendientes-avisos-de-solid-security-telegram-parches-con.md`. Carpeta de trabajo: `~/work/agent-hz498/20261230-0335-cornersalud-parche/` (salidas `.raw`, certificados, borradores de Drive).

## Objetivo
1. Vigía `z4-solid-vigia` funcionando, útil y no pesado. **HECHO.**
2. Parchear lo grave: Corner Salud y PR (Essential Addons ≤ 6.8.12, CVE-2026-151988).
3. Regla de mantenimientos según los avisos. **Decidida por Carlos (abajo); falta escribirla.**
4. Webs sin mantenimiento (issapsicologia, artesaniaarabar): consulta a Nuria y Aida enviada; esperan respuesta.

## Lo que manda ahora: respuestas de Carlos del 30-dic-2026, ~14:20
- 7: en las webs que no mandan avisos (z4studios.com, Don Copión, Decoflor, El Cerebro de Aparicio, NoroesteSalud, clubagencias…), **entrar y cambiar el correo de avisos de Solid a tech@**.
- 8: regla: nivel 1 (🔴 en VIP, parche en 24-48 h) OK; **nivel 2 (🔴 en web con mantenimiento), en 1 semana**; nivel 3 (resto, mantenimiento normal) OK; **Aida y Nuria pueden dar el OK**. **Webs sin mantenimiento (solo hosting): no se hace nada; como mucho se avisa al cliente y él decide con bolsa de horas o contratando mantenimiento; lo deciden Aida y Nuria.**
- **Siguiente tarea, en este mismo chat, al terminar estos puntos:** investigar a fondo la mejor forma de mantener una web (profesionales top, guías, recomendaciones, y mi opinión e inferencias para Z4). Carlos se plantea si mantener por vulnerabilidad sustituye al mantenimiento cada X meses y si hace falta actualizar plugins sin vulnerabilidad.


## Hecho (30-dic, hasta las 14:35; detalle en el historial de Corner Salud y en Agentes IA)
- Vigía instalado a las 04:06 (`claude-config/agent-hz498/scripts/z4-solid-vigia` + `.service` + `.timer`; cada hora, minuto 43; ajustes en `~/.config/z4-solid/`); resumen por web desde las 13:44 (commit 0e271d4).
- Corner Salud: revisada de madrugada; `Search-Replace-DB` cerrada a las 14:31 en cornersalud.com y staging2 (deshacer: `cp -p .htaccess.z4-antes-20261230 .htaccess`); Essential Addons de 6.6.2 a 6.8.15 a las 14:34. Copia en el hosting: `~/z4-copias/20261230-essential-addons/` (**borrar hacia el 30-ene-2027**). «ANTES DE ACTUALIZAR» pide una compra real y GTM/GA4 (G-C44WRPKJCY, GTM-TXKQ3FT): la compra no se ha hecho.
- 09:35: consulta a Nuria y Aida (tema 1554, ficha `/srv/z4-bandeja/20261230-0408-sinmant-fallos-seguridad.md`, dueña esta sesión: **no cerrar este chat**).
- Skill `z4-avisos` y `telegram.md`: fila y línea del vigía, escritas con OK.

## Hecho el 30-dic por la tarde
- Historial de Corner Salud, freno de `z4-url-publica.sh` (af4413b) y error de la revisión de intrusión: cerrados.
- **Regla de mantenimientos:** escrita como añadido (15:30) en la entrada del vigía de [Agentes IA](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.60738ma6ly60) y enviada a Nuria en el tema «Webs sin mantenimiento · fallos de seguridad [id: 1554]» (15:31, mensaje 1581; Aida, de vacaciones hasta el 7-ene, sin mención). **No escrita en los protocolos de mantenimiento:** el general es de Maka (externo) y no puedo ver quién lee el de z4stack; pide OK de Carlos.
- **PR, preparado a medias:** leída la [ficha de mantenimiento](https://docs.google.com/document/d/1a3Rqp44obFhFRw1PsjxYMiWDIlBhctUtidgDpwk1Sm4/edit#heading=h.xsbmo9n6x1r8): Essential Addons no se actualiza solo; «primero probar, y solo si falla rehacer el hardcodeo» (pestañas de Club Agencias); el código está en EC parte 2, que la cuenta de servicio no puede leer (403). Alternativa sin el documento: sacar el parche comparando la carpeta del plugin en producción con la 6.8.9 original antes de actualizar.

Regla del global (30-dic): antes de pedirle algo a Carlos, buscar cómo hacerlo yo. Cerrar una imagen pública de Drive: `~/claude-config/scripts/z4-drive-cerrar.py <ID>`.

## Decisiones de Carlos del 30-dic, 16:20-17:00
- Sin compra de prueba; reviso yo con Chromium. PR «cuando pueda»: no volver a preguntar la hora, tener el plan listo.
- **Agentes IA: OK a separar por tema y solo lo nuevo** (2026 no se mueve).
- «Si es buena idea debes ponerla en el protocolo/skill para la próxima vez… lo ponemos con hook»: hooks hechos (bf1e30b), `z4-web-revisa.py` (493242f).

## 30-dic, desde las 17:10: «Toma las decisiones tú con vía libre reglas z4» (lista [8]) y dos firmas
- **Solid a tech@:** solo lectura en 15 cuentas de SiteGround y z4studios.com (`solid-sg-*.raw`). Ya avisan a tech@: Corner Salud, El Cerebro, SWA, Viraliza, Alavela, Arabar y Cubicaje. **Decoflor: añadido tech@ (17:16)**, comprobado (el cron de WordPress de esa web sigue parado desde abr-2025, pero Solid escanea y envía); antes `[2,91]`, copia en el hosting `~/z4-copias/20261230-solid-avisos/antes.json`. **Sin usuario tech@, sin tocar:** NoroesteSalud, Prof. Farmacéuticos, Don Copión y Af Naturdevise (van a info@z4studios.com), Muriblat (tech.team@) y z4studios.com (carlos@ y nuria@). Un usuario sin permisos no sirve: el validador de Solid lo quita. Holaducha solo admite `web-holaducha`.
- **profesionalesfarmaceuticos.com:** el tema `xmax` (`library/ajax.php`) envía con el correo del visitante como remitente e IONOS lo rechaza: 90 desde mayo (13 en diciembre), el último el 29-dic. Posibles mensajes perdidos. Sin tocar.
- **Corner Salud:** `Search-Replace-DB` y `wp-config-backup.php` movidos a `~/z4-copias/20261230-retirado-de-publico/`; `wp-config.php` limpio; privacidad en borrador desde el 16-oct (página 3467), sin publicar. Ficha creada.
- `z4-web-intrusion-mira.sh` hecho y probado; líneas en las skills `z4-mantenimiento-web` y `z4-incidente`; sugerencias en los dos protocolos. Documentos de Agentes IA: los cuatro títulos valen; cada uno se crea con su primera entrada, enlazado desde Agentes IA.
- «error de correo» que guarda Solid: es antiguo, no indica fallo actual (mirar `wpmailsmtp_debug_events`).

## 30-dic, 17:36-17:45: respuestas a la lista [9]
- 1 «a, OK»: administrador `z4studios_tech` (tech@) creado en Af Naturdevise, Don Copión, Muriblat, NoroesteSalud, Prof. Farmacéuticos y z4studios.com, y en los avisos de Solid.
- 2 «Pregunta a Nuria y que ella decida»: enviado a las 17:41, tema 1584 (mensaje 1586), ficha `/srv/z4-bandeja/20261230-1741-cornersalud-politica-privacidad.md`. Si dice sí: `wp post update 3467 --post_status=publish`, vaciar caché, comprobar 200 y ficha.
- 3 «Esa web no se usa»: Prof. Farmacéuticos, a la lista de estáticas (`prioridades.md`, 13); el formulario no se arregla.
- 4 «Quita a alejandro@, berta@, salvatore@, alain@, jmb@, daniel@… El resto déjalas o si dudas pregunta»: 16 cuentas en 9 webs, sin rol, contraseña aleatoria y sin sesiones (`adm-aplica.php`, `adm-aplica-*.raw`). Detalle y deshacer: [Historial de SiteGround, 30 dic](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit). Duda preguntada: berta@ y daniel@ de z4studios.es, y daniel@ autor en Corner Salud y editor en z4studios.com.
- Don Copión, visto de paso (para su próximo mantenimiento): `php_errorlog` de 371 MB (no se descarga desde fuera, 403) y WP-CLI con plugins da error fatal de WooCommerce (`AbstractSchema.php:98`; ya pasaba el 17 y 19-dic). La web carga.
- 5: hooks instalados (17:35) y probados en chats nuevos (17:41): los dos saltan.

## 30-dic, 18:06-18:25: respuestas a la lista [10]
- 1 «Sí»: Berta y Daniel retirados (18:13) en Af Naturdevise, Decoflor, NoroesteSalud, Viraliza, Corner Salud y staging2. **Falta z4studios.com** (usuario 13 «Maka», editor + um_admin-members): necesita firma `web-z4studios`.
- 2 «No es nada normal!»: jmb@ entró por el botón de SiteGround (`wp_auto_login`), IP búlgara, con una sesión de consola nuestra a la vez (12:37-13:10) que liberó disco. Deducido: Z4 o soporte de SiteGround; falta que Carlos lo confirme.
- **URGENTE, espera OK:** NoroesteSalud (6.9) y staging2.cornersalud.com (6.9.4) sin parche de wp2shell (CVE-2026-63030): pasar a 6.9.12 con copia. Sin señales de intrusión (`w2s-*.raw`). NoroesteSalud tiene caché de objetos, que según Rapid7 lo frena.
- wp-cron parado: NoroesteSalud (mar-2025) y Decoflor (abr-2025). Error en cada página del escritorio de NoroesteSalud: `z4studios-theme/functions.php:434`, `Advanced_Ads_Admin::get_instance()`.
- 3 «OK»: investigación hecha (tres agentes); síntesis en `informe-mantenimiento.md` de la carpeta de trabajo.

## Siguiente paso
1. Con OK: actualizar esas dos webs. 2. Nuria (temas 1554 y 1584). 3. Una línea con enlace en el historial de cada web tocada. 4. Plan de PR con órdenes. 5. Plugins graves de Corner Salud antes del 6-ene. 6. Regla de mantenimientos según lo que decida Carlos.

## Espera a Carlos (lista [11])
OK a actualizar, quién entró el 27-jul, firma de z4studios.com, arreglos de NoroesteSalud y Decoflor, forma de mantener.
