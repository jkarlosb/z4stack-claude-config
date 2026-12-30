# Tarea: avisos de Solid Security - vigía, parches de lo grave y regla de mantenimientos

Chat: «Avisos Solid - Correos de software vulnerable y parches · 026a0a77», https://claude.ai/code/session_01RiKWLo3v6x4cg7QkfVS3j4, `claude --resume 026a0a77-26b1-5a9d-8b99-ac80333e6a2a`. Abierto el 30-dic-2026, 03:10.
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar. Última lista: [14]; la siguiente es [15]. Última letra de bloque: AN; el siguiente bloque es AO y las letras ya no vuelven a A en este chat (regla del 30-dic-2026).
Detalle anterior: `pendientes-avisos-de-solid-security-telegram-parches-con.md`. Carpeta de trabajo: `~/work/agent-hz498/20261230-0335-cornersalud-parche/` (salidas `.raw`, certificados, borradores de Drive).

## Objetivo
1. Vigía `z4-solid-vigia` funcionando, útil y no pesado. **HECHO.**
2. Parchear lo grave: Corner Salud y PR (Essential Addons ≤ 6.8.12, CVE-2026-151988).
3. Regla de mantenimientos según los avisos. **Decidida por Carlos (abajo); falta escribirla.**
4. Webs sin mantenimiento (issapsicologia, artesaniaarabar): consulta a Nuria y Aida enviada; esperan respuesta.

## Lo que manda ahora: respuestas de Carlos del 30-dic-2026, ~14:20
- 7: en las webs que no mandan avisos (z4studios.com, Don Copión, Decoflor, El Cerebro de Aparicio, NoroesteSalud, clubagencias…), **entrar y cambiar el correo de avisos de Solid a tech@**.
- 8: regla: nivel 1 (🔴 en VIP, parche en 24-48 h) OK; **nivel 2 (🔴 en web con mantenimiento), en 1 semana**; nivel 3 (resto, mantenimiento normal) OK; **Aida y Nuria pueden dar el OK**. **Webs sin mantenimiento (solo hosting): no se hace nada; como mucho se avisa al cliente y él decide con bolsa de horas o contratando mantenimiento; lo deciden Aida y Nuria.**
- La investigación de cómo mantener una web, que pidió ahí, está hecha: `informe-mantenimiento.md` (carpeta de trabajo).

## Hecho (30-dic, hasta las 14:35; detalle en el historial de Corner Salud y en Agentes IA)
- Vigía instalado a las 04:06 (`claude-config/agent-hz498/scripts/z4-solid-vigia` + `.service` + `.timer`; cada hora, minuto 43; ajustes en `~/.config/z4-solid/`); resumen por web desde las 13:44 (commit 0e271d4).
- Corner Salud: revisada de madrugada; `Search-Replace-DB` cerrada a las 14:31 en cornersalud.com y staging2 (deshacer: `cp -p .htaccess.z4-antes-20261230 .htaccess`); Essential Addons de 6.6.2 a 6.8.15 a las 14:34. Copia en el hosting: `~/z4-copias/20261230-essential-addons/` (**borrar hacia el 30-ene-2027**). «ANTES DE ACTUALIZAR» pide una compra real y GTM/GA4 (G-C44WRPKJCY, GTM-TXKQ3FT): la compra no se ha hecho.
- 09:35: consulta a Nuria y Aida (tema 1554, ficha `/srv/z4-bandeja/20261230-0408-sinmant-fallos-seguridad.md`, dueña esta sesión: **no cerrar este chat**).
- Skill `z4-avisos` y `telegram.md`: fila y línea del vigía, escritas con OK.

## Hecho el 30-dic por la tarde
- **Regla de mantenimientos:** escrita como añadido (15:30) en la entrada del vigía de [Agentes IA](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.60738ma6ly60) y enviada a Nuria en el tema «Webs sin mantenimiento · fallos de seguridad [id: 1554]» (15:31, mensaje 1581; Aida, de vacaciones hasta el 7-ene, sin mención). **No escrita en los protocolos de mantenimiento:** el general es de Maka (externo) y no puedo ver quién lee el de z4stack; pide OK de Carlos.
- **PR, preparado a medias:** leída la [ficha de mantenimiento](https://docs.google.com/document/d/1a3Rqp44obFhFRw1PsjxYMiWDIlBhctUtidgDpwk1Sm4/edit#heading=h.xsbmo9n6x1r8): Essential Addons no se actualiza solo; «primero probar, y solo si falla rehacer el hardcodeo» (pestañas de Club Agencias); el código está en EC parte 2, que la cuenta de servicio no puede leer (403). Alternativa sin el documento: sacar el parche comparando la carpeta del plugin en producción con la 6.8.9 original antes de actualizar.

Cerrar una imagen pública de Drive: `~/claude-config/scripts/z4-drive-cerrar.py <ID>`.

## Decisiones de Carlos del 30-dic, 16:20-17:00
- Sin compra de prueba; reviso yo con Chromium. PR «cuando pueda»: no volver a preguntar la hora, tener el plan listo.
- **Agentes IA: OK a separar por tema y solo lo nuevo** (2026 no se mueve).
- «Si es buena idea debes ponerla en el protocolo/skill para la próxima vez… lo ponemos con hook»: hooks hechos (bf1e30b), `z4-web-revisa.py` (493242f).

## 30-dic, desde las 17:10: «Toma las decisiones tú con vía libre reglas z4» (lista [8]) y dos firmas
- **Solid a tech@:** solo lectura en 15 cuentas de SiteGround y z4studios.com (`solid-sg-*.raw`). Ya avisan a tech@: Corner Salud, El Cerebro, SWA, Viraliza, Alavela, Arabar y Cubicaje. **Decoflor: añadido tech@ (17:16)**, comprobado (el cron de WordPress de esa web sigue parado desde abr-2025, pero Solid escanea y envía); antes `[2,91]`, copia en el hosting `~/z4-copias/20261230-solid-avisos/antes.json`. **Sin usuario tech@, sin tocar:** NoroesteSalud, Prof. Farmacéuticos, Don Copión y Af Naturdevise (van a info@z4studios.com), Muriblat (tech.team@) y z4studios.com (carlos@ y nuria@). Un usuario sin permisos no sirve: el validador de Solid lo quita. Holaducha solo admite `web-holaducha`.
- **profesionalesfarmaceuticos.com:** el tema `xmax` (`library/ajax.php`) envía con el correo del visitante como remitente e IONOS lo rechaza: 90 desde mayo (13 en diciembre), el último el 29-dic. Posibles mensajes perdidos. Sin tocar.
- **Corner Salud:** `Search-Replace-DB` y `wp-config-backup.php` movidos a `~/z4-copias/20261230-retirado-de-publico/`; `wp-config.php` limpio; privacidad en borrador desde el 16-oct (página 3467), sin publicar. Ficha creada.
- `z4-web-intrusion-mira.sh` hecho y probado; líneas en las skills `z4-mantenimiento-web` y `z4-incidente`; sugerencias en los dos protocolos. Documentos de Agentes IA: los cuatro títulos valen; cada uno se crea con su primera entrada, enlazado desde Agentes IA.

## 30-dic, 17:36-17:45: respuestas a la lista [9]
- 1 «a, OK»: administrador `z4studios_tech` (tech@) creado en Af Naturdevise, Don Copión, Muriblat, NoroesteSalud, Prof. Farmacéuticos y z4studios.com, y en los avisos de Solid.
- 2 «Pregunta a Nuria y que ella decida»: enviado a las 17:41, tema 1584 (mensaje 1586), ficha `/srv/z4-bandeja/20261230-1741-cornersalud-politica-privacidad.md`. Si dice sí: `wp post update 3467 --post_status=publish`, vaciar caché, comprobar 200 y ficha.
- 3 «Esa web no se usa»: Prof. Farmacéuticos, a la lista de estáticas (`prioridades.md`, 13); el formulario no se arregla.
- 4 «Quita a alejandro@, berta@, salvatore@, alain@, jmb@, daniel@… El resto déjalas o si dudas pregunta»: 16 cuentas en 9 webs, sin rol, contraseña aleatoria y sin sesiones (`adm-aplica.php`, `adm-aplica-*.raw`). Detalle y deshacer: [Historial de SiteGround, 30 dic](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit).
- Don Copión, para su próximo mantenimiento: `php_errorlog` de 371 MB y WP-CLI con plugins da error fatal de WooCommerce (`AbstractSchema.php:98`).

## 30-dic, 18:06-19:35: listas [10] y [11] («1. ni idea / vía libre reglas z4»)
- Berta y Daniel retirados (18:13) en 6 webs.
- jmb@ del 27-jul en NoroesteSalud: **era Maka** (historial de EC parte 1). Resuelto.
- **Hecho (19:11-19:23):** NoroesteSalud y staging2.cornersalud.com en WordPress 6.9.12; tareas programadas de NoroesteSalud y Decoflor en marcha; escritorio de NoroesteSalud. Copias en el hosting: `~/z4-copias/20261230-{wp-6912,cron,functions}/`. **No borrar la de Decoflor sin guardar antes su registro de actividad.** Detalle y deshacer: Historial de SiteGround y Documentación Interna de Decoflor (30 dic), y fichas nuevas de las dos webs.
- **Vigía `z4-wp-version-vigia`** (lunes 09:26). Su primer aviso (19:28) fue falso en Holaducha y El Correo del Orinoco (caché): tienen 6.9.12 y 6.7.12. Corregido a las 20:41 (script, General y Drive). Sin parche solo ISSA (6.7.3, sin mantenimiento).
- **Lista [12] (20:3x): 1 y 2 firmas, 3 «a», 4 «OK».** Maka, sin rol en z4studios.com (20:36). Fila en `z4-avisos`. Holaducha no necesitaba actualizarse. Alta en el Orinoco: **sin empezar**, porque la pregunta partía del dato falso.
- **Lista [13] (21:33): «1. OK, a» y «2. a».** Holaducha **hecha** (21:35-21:37): tareas en marcha, alain@ (7) y alejandro@ (6) sin rol, `wp-config-backup.php` fuera de lo público. Detalle y deshacer: su ficha. **Falta la entrada en Drive** (`d-hola.md`): «Permission denied» por sugerencias sin aceptar; insistir a Carlos en cada respuesta.
- **El Correo del Orinoco (`pr-elcorreodelorinoco-hz442`), alta preparada y sin hacer:** `orinoco-alta/` y `orinoco-pegar.txt` (probados en local), llave y alias en `~/.ssh`. Ficha creada. Después del alta: `z4-alta-logs.sh`, restos de Yago y Maka, Z4 Servers, tabla de `work/CLAUDE.md` y HZ442.
- Mantenimiento: en marcha la opción (a), prueba de tres meses; hay que medir las horas; las frecuencias las fija Carlos después. Síntesis: `informe-mantenimiento.md`.
- Seis errores míos en `errores.md`.

## Siguiente paso
1. Lo que conteste Carlos a la [14]. 2. Nuria (temas 1554 y 1584). 3. Plan de PR con órdenes. 4. Plugins graves de Corner Salud antes del 6-ene. 5. Una línea con enlace en el historial de NoroesteSalud. 6. Decoflor: comprobar que bajan las llamadas a wp-cron.php (eran 3.000-5.000 al día).

## Espera a Carlos (lista [14])
1 (AM) aceptar las sugerencias de Hola Ducha. 2 (AM) informe semanal de Holaducha. 3 (AN) lanzar el alta del Orinoco y firmar.
