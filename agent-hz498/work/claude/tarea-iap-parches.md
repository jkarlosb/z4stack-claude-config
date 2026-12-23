# Tarea: IAP parches - fallos explotables sin login (parchear ya en Dinahosting)

Chat: «IAP parches - fallos explotables sin login · 78975076» (`claude --resume 78975076-50ab-5c75-8764-bbe0cbac0f4a`). Desde el 21-dic-2026, 17:04, reabierto por la centralita como `tg-20261219-2117-iap-parche-seguridad`, https://claude.ai/code/session_01RiKWLiY1tzK6WEEqq9cagY (antes, https://claude.ai/code/session_01RiKWLkhjMcnV8wsNVnAtNF). Creado: 19-dic-2026, 19:25. Último «Qué necesito de ti» usado: [14].
Detalle completo del 19-dic (fase 1, lotes, decisiones una a una): `~/work/iap-hz512/20261219-1925-iap-parches-solid/tarea-iap-parches-completo-20261219.md`. Resumido aquí el 21-dic para bajar de 9.500 caracteres.

## Objetivo y alcance
- Cerrar los fallos de IAP (www.internationalacademicprograms.es, web VIP) explotables sin login, en el hosting actual (`iap-internationalacademicprograms-hz503`, Dinahosting), sin esperar a la migración a `iap-hz512`. **Cumplido el 19-dic.**
- Fuera (en pendientes): vigía `z4-solid-vigia`, regla de tech@, migración a `iap-hz512` (A.4/A.5).

## Aprobado por Carlos
- 18-dic: acceso SSH de Claude a Dinahosting; actualizo yo como piloto, con su OK paso a paso. Los OK de las actualizaciones, solo de Carlos.
- 19-dic: parchear ya; lotes 0 a 5; Elementor directo con copia; borrar `creame-whatsapp-me`; copia 30 días en el hosting como excepción (qn10, 19.B); decir a Aida que compruebe GA4/GTM y a Nuria que revise las reseñas (qn9, 17 y 18); futuro acceso de Claude a GA4, «con reglas en skill, etc., todo bien hecho» (en pendientes).

## Acceso al hosting (para el 18-ene-2027)
- SSH del panel cerrado desde el 19-dic: lo activa Carlos (y se desactiva al terminar). Principal `web-iap-dinahosting`, solo desde hz498 y hz511. Carlos firma: `z4-firma web-iap-dinahosting +2h ~/.ssh/z4-ca-mac/llaves/z4-siteground-ca.pub "<tarea>"`; el certificado va a `~/work/iap-hz512/20261219-1925-iap-parches-solid/web-cert.pub`. Entrar: `ssh -F ~/work/iap-hz512/20261219-1925-iap-parches-solid/ssh_config iap-dina`.
- wp-cli: `cd ~/www; /usr/local/bin/php83 -d memory_limit=512M /usr/local/bin/wp …` (el `php` del SSH es 7.0 y falla).

## Hecho el 19-dic (todo comprobado y documentado)
- 12 plugins actualizados y `creame-whatsapp-me` borrado. Solid: de 95 avisos a 0 («Clean», 21:10:49). Sin señales de intrusión (no cubre plugins de pago, BD ni log de Apache antes del 15-dic).
- Copia de antes: `~/z4-parches-20261219/` en el hosting (390 MB: `bd-antes-20261219.sql.gz` y `plugins-themes-antes-20261219.tgz`). **Deshacer un plugin:** `cd ~/www/wp-content/plugins && rm -rf <plugin> && tar xzf ~/z4-parches-20261219/plugins-themes-antes-20261219.tgz --strip-components=1 plugins/<plugin>`.
- Prueba del formulario (Carlos, 20:06): lead 388 en la BD y correo recibido.
- Cloudflare: la purga del plugin no quita todo el HTML viejo (APO); lo quitó Carlos con «Invalidar todo» en el panel.
- Reseñas de Google: desde Elementor 4.4.3 se pintan; en la portada, debajo de las 4 tarjetas; en contacto y país, encima de «Aparecemos en los medios».
- [Historial de IAP, entrada del 19-dic](https://docs.google.com/document/d/1QVyMo3SV0oLZHTrMxLWB7Hg_LO2zFD-v0-dpEAYMCxw/edit?tab=t.0#heading=h.qt3x2m90ser4) y «Update» en «[IMPORTANTE] Antes de actualizar» (sugerencias).
- Tema de Telegram «IAP · parche de seguridad (19-dic) [id: 871]»; mensaje 873 a Aida y Nuria. SSH del panel cerrado por Carlos.

## Hecho el 21-dic (solo lectura; nada cambiado en la web)
- 17:04, Aida: «En GA4 no está vinculado, y en GTM no está la web nueva (la actual)». Su cuenta solo ve GTM-WSTJD84 (antiguo). Captura y scripts (`lead.py`, `gtm.py`) en `iap-hz512/20261219-1925-iap-parches-solid/ga4-gtm-20261221/`.
- Desde fuera (17:05-17:06): la web carga solo GTM-53LSLNGL (versión 23), con GA4 G-JYR54W37YN y Ads AW-822839822. Con el éxito de Forminator simulado y las cookies aceptadas, sale `z4_form_sent` (form 716) y la conversión de Ads `Fn7_CLffpX4QjpSuiAM`; envíos a Google cortados.
- GTM no manda a GA4 ningún evento de formulario (3 etiquetas en pausa). Google Ads solo apunta la conversión si se llega desde un anuncio: el lead 388 puede no salir en ningún sitio sin que haya fallo.
- No comprobado: que lleguen los datos dentro de Ads y GA4; la conversión sin aceptar cookies; qué cuenta tiene GTM-53LSLNGL. La documentación interna se leyó sin saber si tiene sugerencias (`read_doc` dio 502 dos veces).
- [Historial de IAP, entrada del 21-dic](https://docs.google.com/document/d/1QVyMo3SV0oLZHTrMxLWB7Hg_LO2zFD-v0-dpEAYMCxw/edit?tab=t.0#heading=h.si1kzy98e59f) (sugerencia). Respuesta a Aida en el tema 871 (`-respuesta-2.md`).

## Respuesta de Aida (21-dic, 18:45)
- GA4 bien (ve su visita en tiempo real). GTM: sigue viendo solo el contenedor antiguo. **Google Ads, 21-nov a 20-dic: 37 conversiones, todas de clics en teléfono y correo; formulario de contacto, WhatsApp y página de gracias, 0 y «Configuración errónea»** (Google: «Conversions have stopped recording entirely due to a setup error or a broken tag»).
- WhatsApp (plugin quitado) y `/gracias/` (404), explicados. El formulario (`Fn7_CLffpX4QjpSuiAM`, el id correcto según la documentación), no. Casi todo el periodo es anterior al parche.
- 18:46: simulado sin aceptar cookies (`lead-sin-cookies.py`), la conversión también se dispara. **Sin probar: un envío real.** Mi prueba lanza a mano el evento de Forminator.
- Pedido a Aida (`-respuesta-5.md`, 18:46): motivo del error (ratón encima) y conversiones de todo 2026; «Invitaciones» en GTM. Entrada del 21-dic ampliada en el historial.

## 23-dic (solo lectura; nada cambiado)
- Aida aceptó la invitación a GTM. Su captura de Ads: formulario en «Configuración errónea», última conversión 15-nov 13:00, **último ping 19-nov 10:08**. API de Ads (`z4-google-leer.py`): última conversión de formulario, 20-nov.
- Formularios reales (716, sin Z4) después: 23-nov (2), 26, 27, 30-nov, 5-dic: ningún ping. «Clics en teléfonos y email» (mismo GTM, misma cuenta) sí cuenta: 32 en dic, último 22-dic. Falla solo la etiqueta del formulario. AW-822839822/Fn7_CLffpX4QjpSuiAM = acción 264859575, principal. Mi simulación usa el mismo camino (jQuery trigger) que Forminator: no explica la diferencia.
- «Llamadas desde sitio web» (número de Google): 0 desde sep-2025; el Protocolo SEM dice no usar conversiones de llamada.
- Entrada nueva en el historial (sugerencia): `h.be8npg4alyvn`. Aida: `-respuesta-7.md` (11:2x), pedida captura de «Versiones» de GTM.

## Siguiente paso exacto
1. Captura de Versiones de GTM (Aida): ¿se publicó algo hacia el 15-19 nov? La prueba real con Tag Assistant y sin AdBlock (Protocolo SEM, puntos 4 y 6) la hace Carlos con la de la migración (apuntado en pendientes → Migración de IAP).
2. Nuria: respuesta sobre las reseñas (tema 871, sin contestar desde el 19-dic; recordatorio urgente de parte de Carlos el 21-dic a las 18:04, `-respuesta-4.md`). **Ojo:** Borja pidió el 27-oct-2025 que en las páginas de país no salieran en el pie, sino más arriba; el 21-dic, en `/pais/eeuu/internados/` y `/pais/canada/internados/` la plantilla 73338 sale una sola vez y dentro del pie (HTML, solo lectura). Sin saber si se cambió después a propósito: preguntado a Nuria. Corregirlo es un cambio en la web: OK de Carlos.
3. 18-ene-2027: borrar `~/z4-parches-20261219/`, con OK de Carlos, SSH del panel y certificado `web-iap-dinahosting`.
4. Vigilar: leads (el 19-dic, sin uno real desde el 5-dic), `swiper.js` de Jetpack 503 en Hawái y New Hampshire, licencia de Elementor Pro (28-ene-2027).

## Esperando a Carlos
- **Decidido (21-dic, qn11, 20.a):** él mira Google Ads y da acceso a Aida, **solo de lectura** («me gustaría solo acceso lectura»): GTM, cuenta «Usuario» y contenedor GTM-53LSLNGL «Lectura»; GA4, propiedad G-JYR54W37YN, «Lector». Comprobado en la ayuda de Google: con esos permisos no se puede cambiar la configuración.
- **Hecho (Carlos, 21-dic, qn12):** 21, accesos de lectura dados en GTM y GA4 (falta que Aida confirme que entra); 22, la captura de Google Ads la saca Aida, que tiene ahí acceso de **editora**: «id con cuidado» (solo mirar).
- **23, hecho (Carlos, 21-dic, captura):** Aida está en el contenedor bueno (cuenta de GTM «International Academic Programs», distinta de la antigua «IAP») con «Lectura» e **invitación pendiente**; carlos.b@ tiene «Publicación». La tabla dice 3 filas y en la captura se ven 2. Avisada Aida de aceptar (`-respuesta-6.md`).
- [15] (23-dic): 24, quién es la tercera persona con acceso; 25, la prueba real del formulario mirando Google Ads. **Esperando a Aida** (Versiones de GTM) y **a Nuria** (reseñas).
