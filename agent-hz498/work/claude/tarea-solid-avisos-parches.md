# Tarea: avisos de Solid Security - vigía, parches de lo grave y regla de mantenimientos

Chat: «Avisos Solid - Correos de software vulnerable y parches · 026a0a77», https://claude.ai/code/session_01RiKWLo3v6x4cg7QkfVS3j4, `claude --resume 026a0a77-26b1-5a9d-8b99-ac80333e6a2a`. Abierto el 30-dic-2026, 03:10.
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar. Última lista: [24]; la siguiente es [25]. Última letra de bloque: BT; el siguiente bloque es BU y las letras ya no vuelven a A en este chat (regla del 30-dic-2026).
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
- **Solid a tech@:** hecho en todas las de SiteGround y z4studios.com (Decoflor, 17:16; las seis sin usuario tech@, con la lista [9]).
- **profesionalesfarmaceuticos.com:** el tema `xmax` (`library/ajax.php`) envía con el correo del visitante como remitente e IONOS lo rechaza: 90 desde mayo (13 en diciembre), el último el 29-dic. Posibles mensajes perdidos. Sin tocar.
- **Corner Salud:** `Search-Replace-DB` y `wp-config-backup.php` movidos a `~/z4-copias/20261230-retirado-de-publico/`; `wp-config.php` limpio. Ficha creada.
- `z4-web-intrusion-mira.sh` hecho y probado; líneas en las skills `z4-mantenimiento-web` y `z4-incidente`; sugerencias en los dos protocolos. Documentos de Agentes IA: los cuatro títulos valen; cada uno se crea con su primera entrada, enlazado desde Agentes IA.

## 30-dic, 17:36-17:45: respuestas a la lista [9]
- 1 «a, OK»: administrador `z4studios_tech` (tech@) creado en Af Naturdevise, Don Copión, Muriblat, NoroesteSalud, Prof. Farmacéuticos y z4studios.com, y en los avisos de Solid.
- 2 «Pregunta a Nuria y que ella decida»: enviado a las 17:41, tema 1584 (mensaje 1586), ficha `/srv/z4-bandeja/20261230-1741-cornersalud-politica-privacidad.md`. **Nuria, 31-dic 11:03: «A) sí, publícala tal como estaba».** Hecho (31-dic).
- 3 «Esa web no se usa»: Prof. Farmacéuticos, a la lista de estáticas (`prioridades.md`, 13); el formulario no se arregla.
- 4 «Quita a alejandro@, berta@, salvatore@, alain@, jmb@, daniel@… El resto déjalas o si dudas pregunta»: 16 cuentas en 9 webs, sin rol, contraseña aleatoria y sin sesiones. Detalle y deshacer: [Historial de SiteGround, 30 dic](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit).

## 30-dic, 18:06-19:35: listas [10] y [11] («1. ni idea / vía libre reglas z4»)
- **Hecho (19:11-19:23):** NoroesteSalud y staging2.cornersalud.com en 6.9.12 y tareas de NoroesteSalud y Decoflor en marcha: ver sus fichas. **No borrar la copia de Decoflor sin guardar antes su registro.**
- **Vigía `z4-wp-version-vigia`** (lunes 09:26). Su primer aviso (19:28) fue falso en Holaducha y El Correo del Orinoco (caché): tienen 6.9.12 y 6.7.12. Corregido a las 20:41 (script, General y Drive). Sin parche solo ISSA (6.7.3, sin mantenimiento).
- **Lista [12] (20:3x): 1 y 2 firmas, 3 «a», 4 «OK».** Maka, sin rol en z4studios.com (20:36). Fila en `z4-avisos`. Holaducha no necesitaba actualizarse.
- **Lista [13] (21:33): «1. OK, a» y «2. a».** Holaducha **hecha** (21:35-21:37): tareas en marcha, alain@ (7) y alejandro@ (6) sin rol, `wp-config-backup.php` fuera de lo público. Detalle y deshacer: su ficha. Entrada en Drive subida el 31-dic.
- **El Correo del Orinoco:** alta hecha por Carlos el 31-dic, 00:32; lectura probada.
- Mantenimiento: en marcha la opción (a), prueba de tres meses; hay que medir las horas; las frecuencias las fija Carlos después. Síntesis: `informe-mantenimiento.md`.

## Listas [14] y [15] (31-dic, 00:33-02:11)
Hecho: remitente de Holaducha, alta y copias del Orinoco, tres cuentas bloqueadas. **Error mío:** llené el disco; web caída 01:41-01:58. Detalle: ficha y HZ442.

## 31-dic, 02:2x-15:30: listas [16]-[19]
- Control `z4-hook-docker-log` instalado (02:36) y skill `z4-copia-drive` cambiada (OK). `z4-copia-comprueba.sh`, estrenado: bien.
- **Corner Salud:** política de privacidad publicada a las 15:08 por decisión de Nuria (11:03); documentado en su historial con captura; Nuria avisada (tema 1584, mensajes 1646 y 1647). **Nuria, 31-dic 16:13 y 16:16:** no se avisa al cliente y pide que quite yo «Z4» del título de la página 3467. **Error mío (errores.md):** publicada con `--skip-plugins`, la canónica de Yoast quedó en `?page_id=3467`. **Las dos cosas, arregladas el 31-dic, 17:47**, comprobadas, documentadas y Nuria avisada (mensaje 1652).
- **Orinoco (firma `root-orinoco`, 15:01-16:02; puntos 3-6 con «OK y vía libre reglas z4»):** copias al mínimo aplicadas (15:10) y comprobadas; restos de 2025 borrados (apartados registros y configuración en `/root/z4-restos-web.20251223`); rotación con logrotate del servidor; `do-backup.sh` sin claves (commit local 6d67a33: **se queda en local**, Carlos, lista [21]); `acl` no se instala. Disco 48 %. Documentado en HZ442 (sugerencia), Z4 Servers (Webs U18 y Servers U74) y ficha.
- **Carlos, 31-dic ~15:05:** 7 «Ok, a, pero la docu debe ser modular… Tener la misma info en z4 servers y en ficha es un potencial problema, así que dale solución. En un sitio está la info, en otro el enlace»; 8 (vigía de copias) «Déjalo por ahora»; 9 el correo de prueba de Holaducha «Sí, llegó».
- **Error mío apuntado (errores.md):** el horario de copias del Orinoco estaba en la hoja y en la ficha. Arreglado: la hoja manda (Webs, columna «Backups») y la ficha enlaza. Las 21 fichas, hechas (17:56).

## 31-dic, 17:44: respuestas a la [21] («vía libre reglas z4»)
- 1 firma (título de Corner Salud): hecho. 2 «OK» a preparar la línea de WP-CLI: diff en la [22]. 3 «OK, hazlo sin enseñarme el texto»: línea en la cabecera de las 21 fichas. 4 «OK»: pasada de copias hecha, hoja al día y niveles propuestos. 5 «A»: 6d67a33 no se sube.

## 31-dic, 18:07: «via libre reglas z4. Haz lo que puedas hacer tú. Lo que solo pueda hacer yo sí o sí, me lo dices al final y lo haré mañana» (OK a los cinco puntos de la [23], opción a)
- Lanzador: `claude-config/resources-hz458/scripts/z4-akeeba-niveles.sh` (simula/aplica/deshacer), simulado en solo lectura con el fichero real: 84 → 45 líneas. Falta `root-resources`.
- **Hecho sin firma:** guiones `z4-sg-quita-llave-fija.sh` y `z4-copia-tuberia.sh` (probados con servidores simulados), línea de WP-CLI en `z4-accesos-servidor/servidores.md`, norma en Backups (#heading=h.bhwga4yidlie, sugerencia) y columna AD «Nivel de copias». Detalle: `pendientes-copias-por-niveles-menos-copias-en-webs-no-vip.md`.
- Firmas para el 1-ene: `web-sg-todas`, `root-resources`, `root-staging`. La `web-sg-todas` del 31-dic era para otra cosa: no usarla para esto.

## Siguiente paso
1. Con las firmas del 1-ene ([24]): lanzador de Akeeba, llave fija de SWA Spain y copia de Artesanía Arabar (primero `--prueba`). Después, columna «Backups» y «Estado» de la norma. 2. El 1-ene, mirar la completa de AF Naturdevise (03:00); el 2-ene, que el Orinoco solo sube el volcado; el 4-ene, informe de Holaducha y vigías. 3. Nuria (1554). 4. Plan de PR. 5. Plugins de Corner Salud antes del 6-ene. 6. NoroesteSalud, una línea; Decoflor, wp-cron.php.

Aviso del chat a85452be (31-dic): antes de escribir en un Doc, `~/.claude/skills/z4-google-docs/edicion-directa.md`; servidores, en `servidores.md`.
