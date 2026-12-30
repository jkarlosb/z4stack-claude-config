# Tarea: avisos de Solid Security - vigía, parches de lo grave y regla de mantenimientos

Chat: «Avisos Solid - Correos de software vulnerable y parches · 026a0a77», https://claude.ai/code/session_01RiKWLo3v6x4cg7QkfVS3j4, `claude --resume 026a0a77-26b1-5a9d-8b99-ac80333e6a2a`. Abierto el 30-dic-2026, 03:10.
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar. Última lista: [9]; la siguiente es [10]. Última letra de bloque: R; el siguiente bloque es S y las letras ya no vuelven a A en este chat (regla del 30-dic-2026).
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

## Respuestas de Carlos del 30-dic, ~16:20 (leídas como respuesta a la lista [5], de 5 puntos; dicho a Carlos)
- 1 «ok»: ampliar `z4-hook-fichas`: hecho (bf1e30b), falta instalar.
- 2: sin compra de prueba; revisar yo con Chromium. **Hecho a las 16:31**: una página de cada tipo y el recorrido hasta la pantalla de pago (4 métodos, 50 €), sin enviar; añadido en el historial de Corner Salud; `revision-chromium-*.raw`, `revision-compra-*.raw`, `capturas/`.
- 3: PR «cuando pueda»: no volver a preguntar la hora; tener el plan listo.
- 4: OK al plan de Agentes IA, con duda de si separar el historial general del de Zerebro. Opinión dada (lista [7], bloque H): separar hacia delante, por tema y no por autor, sin mover lo de 2026; datos: 108 entradas, 295.000 caracteres: Zerebro 27 %, Zentralita 23 %, vigías 19 %, accesos 7 %, otros 22 %. Espera su decisión; crear documentos, con título, sitio y enlace desde el Índice.
- 5: sigue en Fable; recomendado volver a Opus.

## 30-dic, ~17:00: Carlos: «si es buena idea debes ponerla en el protocolo/skill para la próxima vez, esto siempre debes pensarlo, si no lo has hecho dímelo y lo ponemos con hook» y «1. OK»
- **Agentes IA: OK a separar por tema y solo lo nuevo** (2026 no se mueve). Falta su OK a título, sitio y enlace de cada documento (lista [8]).
- Hecho: `scripts/z4-web-revisa.py` (una página por tipo, 404 y compra sin enviar pedido; probado en local y en Corner Salud) y aviso de no-200 en `z4-web-paginas.py` (493242f). Hooks `z4-hook-mejora` (cierre con «Qué falta» sin «Para la próxima vez: …») y ampliación de `z4-hook-fichas` (bf1e30b), 22 de 22 casos, **sin instalar**.
- **Corner Salud: /politica-de-privacidad/ da 404** (pie, menú, portada; existía el 7-may-2025). Error mío por no contarlo (`errores.md`, cerrado); anotado en el historial (sugerencia, 17:07). Mirar con wp-cli en cuanto haya firma `web-sg-todas`; no crear ni cambiar nada sin Carlos.
- Tras instalar los hooks: probarlos en un chat nuevo, fila en Agentes IA → Scripts y cerrar en `errores.md` la fila «preguntar sin buscar antes».

## 30-dic, desde las 17:10: «Toma las decisiones tú con vía libre reglas z4» (lista [8]) y dos firmas
- **Solid a tech@:** solo lectura en 15 cuentas de SiteGround y z4studios.com (`solid-sg-*.raw`). Ya avisan a tech@: Corner Salud, El Cerebro, SWA, Viraliza, Alavela, Arabar y Cubicaje. **Decoflor: añadido tech@ (17:16)**, comprobado (el cron de WordPress de esa web sigue parado desde abr-2025, pero Solid escanea y envía); antes `[2,91]`, copia en el hosting `~/z4-copias/20261230-solid-avisos/antes.json`. **Sin usuario tech@, sin tocar:** NoroesteSalud, Prof. Farmacéuticos, Don Copión y Af Naturdevise (van a info@z4studios.com), Muriblat (tech.team@) y z4studios.com (carlos@ y nuria@). Un usuario sin permisos no sirve: el validador de Solid lo quita. Holaducha solo admite `web-holaducha`.
- **profesionalesfarmaceuticos.com:** el tema `xmax` (`library/ajax.php`) envía con el correo del visitante como remitente e IONOS lo rechaza: 90 desde mayo (13 en diciembre), el último el 29-dic. Posibles mensajes perdidos. Sin tocar.
- **Corner Salud:** `Search-Replace-DB` y `wp-config-backup.php` movidos a `~/z4-copias/20261230-retirado-de-publico/`; `wp-config.php` limpio; privacidad en borrador desde el 16-oct (página 3467), sin publicar. Ficha creada.
- `z4-web-intrusion-mira.sh` hecho y probado; líneas en las skills `z4-mantenimiento-web` y `z4-incidente`; sugerencias en los dos protocolos. Documentos de Agentes IA: los cuatro títulos valen; cada uno se crea con su primera entrada, enlazado desde Agentes IA.
- «error de correo» que guarda Solid: es antiguo, no indica fallo actual (mirar `wpmailsmtp_debug_events`).

## Siguiente paso
1. Cuando Carlos instale los hooks: probarlos en un chat nuevo, fila en Agentes IA → Scripts y cerrar «preguntar sin buscar antes» en `errores.md`.
2. Plan de PR con órdenes. 3. Resto de plugins graves de Corner Salud antes del 6-ene. 4. Respuesta de Nuria (tema 1554). 5. Investigación de mantenimientos (decir antes modelo y coste).

## Espera a Carlos (lista [9])
Publicar la privacidad de Corner Salud; instalar los hooks; qué hacer con el formulario de Profesionales Farmacéuticos; adónde llega info@z4studios.com y tech.team@; administradores antiguos en las webs.
