# Tarea: avisos de Solid Security - vigía, parches de lo grave y regla de mantenimientos

Chat: «Avisos Solid - Correos de software vulnerable y parches · 026a0a77», https://claude.ai/code/session_01RiKWLo3v6x4cg7QkfVS3j4, `claude --resume 026a0a77-26b1-5a9d-8b99-ac80333e6a2a`. Abierto el 30-dic-2026, 03:10.
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar. Última lista: [18]; la siguiente es [19]. Última letra de bloque: AZ; el siguiente bloque es BA y las letras ya no vuelven a A en este chat (regla del 30-dic-2026).
Detalle anterior: `pendientes-avisos-de-solid-security-telegram-parches-con.md`. Carpeta de trabajo: `~/work/agent-hz498/20261230-0335-cornersalud-parche/` (salidas `.raw`, certificados, borradores de Drive).

## Objetivo
1. Vigía `z4-solid-vigia` funcionando, útil y no pesado. **HECHO.**
2. Parchear lo grave: Corner Salud y PR (Essential Addons ≤ 6.8.12, CVE-2026-151988).
3. Regla de mantenimientos según los avisos. **Decidida por Carlos (abajo); falta escribirla.**
4. Webs sin mantenimiento (issapsicologia, artesaniaarabar): consulta a Nuria y Aida enviada; esperan respuesta.

## Lo que manda ahora: respuestas de Carlos del 30-dic-2026, ~14:20
- 7: en las webs que no mandan avisos (z4studios.com, Don Copión, Decoflor, El Cerebro de Aparicio, NoroesteSalud, clubagencias…), **entrar y cambiar el correo de avisos de Solid a tech@**.
- 8: regla: nivel 1 (🔴 en VIP, parche en 24-48 h) OK; **nivel 2 (🔴 en web con mantenimiento), en 1 semana**; nivel 3 (resto, mantenimiento normal) OK; **Aida y Nuria pueden dar el OK**. **Webs sin mantenimiento (solo hosting): no se hace nada; como mucho se avisa al cliente y él decide con bolsa de horas o contratando mantenimiento; lo deciden Aida y Nuria.**

## Hecho (30-dic, hasta las 14:35; detalle en el historial de Corner Salud y en Agentes IA)
- Vigía `z4-solid-vigia` instalado a las 04:06 (cada hora, minuto 43; ajustes en `~/.config/z4-solid/`); resumen por web desde las 13:44.
- Corner Salud: revisada de madrugada; `Search-Replace-DB` cerrada a las 14:31 en cornersalud.com y staging2; Essential Addons de 6.6.2 a 6.8.15 a las 14:34. Copia en el hosting: `~/z4-copias/20261230-essential-addons/` (**borrar hacia el 30-ene-2027**). «ANTES DE ACTUALIZAR» pide una compra real y GTM/GA4 (G-C44WRPKJCY, GTM-TXKQ3FT): la compra no se ha hecho.
- 09:35: consulta a Nuria y Aida (tema 1554, ficha `/srv/z4-bandeja/20261230-0408-sinmant-fallos-seguridad.md`, dueña esta sesión: **no cerrar este chat**).

## Hecho el 30-dic por la tarde
- **Regla de mantenimientos:** escrita como añadido (15:30) en la entrada del vigía de [Agentes IA](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.60738ma6ly60) y enviada a Nuria en el tema «Webs sin mantenimiento · fallos de seguridad [id: 1554]» (15:31, mensaje 1581; Aida, de vacaciones hasta el 7-ene, sin mención). **No escrita en los protocolos de mantenimiento:** el general es de Maka (externo) y no puedo ver quién lee el de z4stack; pide OK de Carlos.
- **PR, preparado a medias:** leída la [ficha de mantenimiento](https://docs.google.com/document/d/1a3Rqp44obFhFRw1PsjxYMiWDIlBhctUtidgDpwk1Sm4/edit#heading=h.xsbmo9n6x1r8): Essential Addons no se actualiza solo; «primero probar, y solo si falla rehacer el hardcodeo» (pestañas de Club Agencias); el código está en EC parte 2, que la cuenta de servicio no puede leer (403). Alternativa sin el documento: sacar el parche comparando la carpeta del plugin en producción con la 6.8.9 original antes de actualizar.

## Decisiones de Carlos del 30-dic, 16:20-17:00
- Sin compra de prueba; reviso yo con Chromium. PR «cuando pueda»: no volver a preguntar la hora, tener el plan listo.
- **Agentes IA: OK a separar por tema y solo lo nuevo** (2026 no se mueve).
- «Si es buena idea debes ponerla en el protocolo/skill para la próxima vez… lo ponemos con hook»: hooks hechos (bf1e30b), `z4-web-revisa.py` (493242f).

## 30-dic, desde las 17:10: «Toma las decisiones tú con vía libre reglas z4» (lista [8]) y dos firmas
- **Solid a tech@:** solo lectura en 15 cuentas de SiteGround y z4studios.com (`solid-sg-*.raw`). Ya avisan a tech@: Corner Salud, El Cerebro, SWA, Viraliza, Alavela, Arabar y Cubicaje. **Decoflor: añadido tech@ (17:16)**, comprobado; antes `[2,91]`, copia en el hosting `~/z4-copias/20261230-solid-avisos/antes.json`. **Sin usuario tech@, sin tocar:** NoroesteSalud, Prof. Farmacéuticos, Don Copión y Af Naturdevise (van a info@z4studios.com), Muriblat (tech.team@) y z4studios.com (carlos@ y nuria@). Un usuario sin permisos no sirve: el validador de Solid lo quita. Holaducha solo admite `web-holaducha`.
- **profesionalesfarmaceuticos.com:** el tema `xmax` (`library/ajax.php`) envía con el correo del visitante como remitente e IONOS lo rechaza: 90 desde mayo (13 en diciembre), el último el 29-dic. Posibles mensajes perdidos. Sin tocar.
- **Corner Salud:** `Search-Replace-DB` y `wp-config-backup.php` movidos a `~/z4-copias/20261230-retirado-de-publico/`; `wp-config.php` limpio; privacidad en borrador desde el 16-oct (página 3467), sin publicar. Ficha creada.
- `z4-web-intrusion-mira.sh` hecho y probado; líneas en las skills `z4-mantenimiento-web` y `z4-incidente`; sugerencias en los dos protocolos. Documentos de Agentes IA: los cuatro títulos valen; cada uno se crea con su primera entrada, enlazado desde Agentes IA.

## 30-dic, 17:36-17:45: respuestas a la lista [9]
- 1 «a, OK»: administrador `z4studios_tech` (tech@) creado en Af Naturdevise, Don Copión, Muriblat, NoroesteSalud, Prof. Farmacéuticos y z4studios.com, y en los avisos de Solid.
- 2 «Pregunta a Nuria y que ella decida»: enviado a las 17:41, tema 1584 (mensaje 1586), ficha `/srv/z4-bandeja/20261230-1741-cornersalud-politica-privacidad.md`. Si dice sí: `wp post update 3467 --post_status=publish`, vaciar caché, comprobar 200 y ficha.
- 3 «Esa web no se usa»: Prof. Farmacéuticos, a la lista de estáticas (`prioridades.md`, 13); el formulario no se arregla.
- 4 «Quita a alejandro@, berta@, salvatore@, alain@, jmb@, daniel@… El resto déjalas o si dudas pregunta»: 16 cuentas en 9 webs, sin rol, contraseña aleatoria y sin sesiones. Detalle y deshacer: [Historial de SiteGround, 30 dic](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit).
- Don Copión, para su próximo mantenimiento: `php_errorlog` de 371 MB y WP-CLI con plugins da error fatal de WooCommerce (`AbstractSchema.php:98`).

## 30-dic, 18:06-19:35: listas [10] y [11] («1. ni idea / vía libre reglas z4»)
- Berta y Daniel retirados (18:13) en 6 webs.
- jmb@ del 27-jul en NoroesteSalud: **era Maka** (historial de EC parte 1). Resuelto.
- **Hecho (19:11-19:23):** NoroesteSalud y staging2.cornersalud.com en WordPress 6.9.12; tareas programadas de NoroesteSalud y Decoflor en marcha; escritorio de NoroesteSalud. Copias en el hosting: `~/z4-copias/20261230-{wp-6912,cron,functions}/`. **No borrar la de Decoflor sin guardar antes su registro de actividad.** Detalle y deshacer: Historial de SiteGround y Documentación Interna de Decoflor (30 dic), y fichas nuevas de las dos webs.
- **Vigía `z4-wp-version-vigia`** (lunes 09:26). Su primer aviso (19:28) fue falso en Holaducha y El Correo del Orinoco (caché): tienen 6.9.12 y 6.7.12. Corregido a las 20:41 (script, General y Drive). Sin parche solo ISSA (6.7.3, sin mantenimiento).
- **Lista [12] (20:3x): 1 y 2 firmas, 3 «a», 4 «OK».** Maka, sin rol en z4studios.com (20:36). Fila en `z4-avisos`. Holaducha no necesitaba actualizarse. Alta en el Orinoco: **sin empezar**, porque la pregunta partía del dato falso.
- **Lista [13] (21:33): «1. OK, a» y «2. a».** Holaducha **hecha** (21:35-21:37): tareas en marcha, alain@ (7) y alejandro@ (6) sin rol, `wp-config-backup.php` fuera de lo público. Detalle y deshacer: su ficha. Entrada en Drive subida el 31-dic.
- **El Correo del Orinoco:** alta hecha por Carlos el 31-dic, 00:32; lectura probada. **Sin copias desde dic-2025 y disco al 97 %**: datos en su ficha y HZ442; plan en los pendientes de Solid.
- Mantenimiento: en marcha la opción (a), prueba de tres meses; hay que medir las horas; las frecuencias las fija Carlos después. Síntesis: `informe-mantenimiento.md`.

## Listas [14] y [15] (31-dic, 00:33-02:11)
Hecho: remitente de Holaducha, alta y copias del Orinoco, disco al 87 % y tres cuentas bloqueadas. **Error mío:** llené el disco al comprobar la copia; web caída 01:41-01:58. Detalle: ficha y HZ442. Aviso poscuántico de SSH, para otro chat.

## Listas [16] y [17] (31-dic, 02:2x-02:4x)
Control `z4-hook-docker-log` instalado por Carlos (02:36) y comprobado; skill `z4-copia-drive` cambiada (OK); error cerrado. `z4-copia-comprueba.sh`, sin primer uso real. **Orinoco, OK de Carlos a muy pocas copias** (BD día 2 de cada mes; ficheros y configuración, 2-jun y 2-dic; sin `--data`): sin aplicar, falta firma `root-orinoco`; plan en su ficha. **Pide además** menos copias en todas las no VIP y dónde apuntarlo: `pendientes-copias-por-niveles-menos-copias-en-webs-no-vip.md`. Chat en Fable desde las 02:4x: avisar de volver a Opus.

## Siguiente paso
1. Respuestas a la [18] (firma root del Orinoco, niveles de copias, restos de disco). 2. Orinoco con esa firma: `.env`, recrear `backups`, un volcado de prueba y comprobarlo con `z4-copia-comprueba.sh`; documentar en HZ442 y Z4 Servers. 3. Nuria (1554 y 1584). 4. Plan de PR. 5. Plugins de Corner Salud antes del 6-ene. 6. NoroesteSalud, una línea. 7. Decoflor, wp-cron.php.
