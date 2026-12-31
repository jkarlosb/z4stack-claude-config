# Tarea: avisos de Solid Security - vigía, parches de lo grave y regla de mantenimientos

Chat: «Avisos Solid - Correos de software vulnerable y parches · 026a0a77», https://claude.ai/code/session_01RiKWLo3v6x4cg7QkfVS3j4, `claude --resume 026a0a77-26b1-5a9d-8b99-ac80333e6a2a`. Abierto el 30-dic-2026, 03:10.
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar. Última lista: [20]; la siguiente es [21]. Última letra de bloque: BF; el siguiente bloque es BG y las letras ya no vuelven a A en este chat (regla del 30-dic-2026).
Detalle anterior: `pendientes-avisos-de-solid-security-telegram-parches-con.md`. Carpeta de trabajo: `~/work/agent-hz498/20261230-0335-cornersalud-parche/` (salidas `.raw`, certificados, borradores de Drive).

## Objetivo
1. Vigía `z4-solid-vigia` funcionando, útil y no pesado. **HECHO.**
2. Parchear lo grave: Corner Salud y PR (Essential Addons ≤ 6.8.12, CVE-2026-151988).
3. Regla de mantenimientos según los avisos. **Decidida por Carlos (abajo); falta escribirla.**
4. Webs sin mantenimiento (issapsicologia, artesaniaarabar): consulta a Nuria y Aida enviada; esperan respuesta.

## Lo que manda ahora: respuestas de Carlos del 30-dic-2026, ~14:20
- 7: en las webs que no mandan avisos (z4studios.com, Don Copión, Decoflor, El Cerebro de Aparicio, NoroesteSalud, clubagencias…), **entrar y cambiar el correo de avisos de Solid a tech@**.
- 8: regla: nivel 1 (🔴 en VIP, parche en 24-48 h) OK; **nivel 2 (🔴 en web con mantenimiento), en 1 semana**; nivel 3 (resto, mantenimiento normal) OK; **Aida y Nuria pueden dar el OK**. **Webs sin mantenimiento (solo hosting): no se hace nada; como mucho se avisa al cliente y él decide con bolsa de horas o contratando mantenimiento; lo deciden Aida y Nuria.**

## Hecho (30-dic, hasta las 14:35): vigía instalado, Corner Salud revisada y Essential Addons 6.8.15; consulta a Nuria y Aida en el tema 1554 (ficha `/srv/z4-bandeja/20261230-0408-sinmant-fallos-seguridad.md`: **no cerrar este chat**). Copia `~/z4-copias/20261230-essential-addons/`, borrar hacia el 30-ene-2027.

## Hecho el 30-dic por la tarde
- Regla de mantenimientos escrita en Agentes IA y enviada a Nuria (tema 1554); no está en los protocolos de mantenimiento (pide OK de Carlos). PR: plan sin preparar; el parche se saca comparando con la 6.8.9 original.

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
- 2 «Pregunta a Nuria y que ella decida»: enviado a las 17:41, tema 1584 (mensaje 1586), ficha `/srv/z4-bandeja/20261230-1741-cornersalud-politica-privacidad.md`. **Nuria, 31-dic 11:03: «A) sí, publícala tal como estaba».** Falta firma `web-cornersalud` (pedida en la [19]); después `wp post update 3467 --post_status=publish`, caché, 200 y ficha.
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
Hecho: remitente de Holaducha, alta y copias del Orinoco, disco al 87 % y tres cuentas bloqueadas. **Error mío:** llené el disco al comprobar la copia; web caída 01:41-01:58. Detalle: ficha y HZ442.

## 31-dic, 02:2x-15:30: listas [16]-[19]
- Control `z4-hook-docker-log` instalado (02:36) y skill `z4-copia-drive` cambiada (OK). `z4-copia-comprueba.sh`, estrenado: bien.
- **Corner Salud:** política de privacidad publicada a las 15:08 por decisión de Nuria (11:03); documentado en su historial con captura; Nuria avisada (tema 1584, mensajes 1646 y 1647). **Nuria, 31-dic 16:13:** no se avisa al cliente; pregunta cómo quitar «Z4» de la pestaña (es el título de la página 3467). Texto pasado a Zentralita (16:14, envío sin confirmar): lo cambia ella con «Edición rápida»; si lo pide, lo compruebo desde fuera.
- **Orinoco (firma `root-orinoco`, 15:01-16:02; puntos 3-6 con «OK y vía libre reglas z4»):** copias al mínimo aplicadas (15:10) y comprobadas; restos de 2025 borrados (apartados registros y configuración en `/root/z4-restos-web.20251223`); rotación con logrotate del servidor; `do-backup.sh` sin claves (commit local 6d67a33, sin subir); `acl` no se instala. Disco 48 %. Documentado en HZ442 (sugerencia), Z4 Servers (Webs U18 y Servers U74) y ficha.
- **Carlos, 31-dic ~15:05:** 7 «Ok, a, pero la docu debe ser modular… Tener la misma info en z4 servers y en ficha es un potencial problema, así que dale solución. En un sitio está la info, en otro el enlace»; 8 (vigía de copias) «Déjalo por ahora»; 9 el correo de prueba de Holaducha «Sí, llegó».
- **Error mío apuntado (errores.md):** el horario de copias del Orinoco estaba en la hoja y en la ficha. Arreglado: la hoja manda (Webs, columna «Backups») y la ficha enlaza. Falta hacer lo mismo en las demás fichas, dentro de la pasada del punto 7.

## Siguiente paso
1. Pasada de solo lectura web a web (no VIP): cómo copia cada una, nivel propuesto y tabla para Carlos; nada se cambia hasta su aprobación. Los datos de copias, solo en Z4 Servers → Webs; en cada ficha, el enlace. Detalle: `pendientes-copias-por-niveles-menos-copias-en-webs-no-vip.md`. Necesita firma `web-sg-todas` (y `web-holaducha`). 2. Respuestas a la [20]. 3. Mirar el 2-ene que el Orinoco solo sube el volcado. 4. Nuria (1554). 5. Plan de PR. 6. Plugins de Corner Salud antes del 6-ene. 7. NoroesteSalud, una línea; Decoflor, wp-cron.php.
