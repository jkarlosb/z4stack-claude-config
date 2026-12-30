# Tarea: avisos de Solid Security - vigía, parches de lo grave y regla de mantenimientos

Chat: «Avisos Solid - Correos de software vulnerable y parches · 026a0a77», https://claude.ai/code/session_01RiKWLo3v6x4cg7QkfVS3j4, `claude --resume 026a0a77-26b1-5a9d-8b99-ac80333e6a2a`. Abierto el 30-dic-2026, 03:10.
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar. Última lista: [3]; la siguiente es [4].
Detalle anterior: `pendientes-avisos-de-solid-security-telegram-parches-con.md` (encargo del 11-dic, diseño y datos del 30-dic).

## Objetivo
1. Vigía `z4-solid-vigia` funcionando en agent-hz498 (Carlos, 30-dic: «espero que mañana ya esté el vigia funcionando»), útil y no pesado.
2. Parchear lo grave sin login: Corner Salud y PR (Essential Addons ≤ 6.8.12, CVE-2026-151988).
3. Regla para ordenar los mantenimientos según los avisos (Carlos pide más detalle para decidir).
4. Qué hacer con issapsicologia y artesaniaarabar (sin mantenimiento contratado): preguntar a Nuria y Aida.

## Aprobado por Carlos (30-dic-2026)
- 03:3x, qn2: (1) firma `web-cornersalud` hasta las 05:33 para **revisar en solo lectura** si han entrado; actualizar, con su OK después de ver el resultado. (2) PR: «Mañana». (3) Vigía: OK, «que no sea pesado, que agrupes los avisos o que avises solo con algo muy grave… si se te dice por Telegram que no es importante o que son muchos avisos, lo vayas optimizando con el rodaje sin darme más trabajo, tú solo con via libre… Quizá puedes empezar con un aviso cada x dias… no puedo estar todo el dia parchando webs, y menos las que no son importantes». (4) Regla de mantenimientos: «Me gusta, pero necesito más info/detalle para decidir». (5) «Coméntaselo a Nuria y a Aida, explicales bien lo que pasa y me dices con lo que opinen ellas.»
- 03:4x: «toma la decisión sabiamente, te doy via libre reglas z4, y cuando termines explicame bien las decisiones tomadas y por qué. Me voy a dormir… cualquier urgencia mandame una notificacion.» Leído como vía libre para el vigía en agent-hz498. **Corner Salud (VIP) no entra: solo lectura; cualquier cambio, con su OK.**

## Hecho
- 03:10-03:25: los avisos llegan (182 correos, 13 webs). Fallo urgente localizado. Error mío con equipate77 (va con su migración; registrado en `errores.md`).
- 03:39-03:45, **Corner Salud, revisión en solo lectura** (carpeta `~/work/agent-hz498/20261230-0335-cornersalud-parche/`: `ssh_config`, `web-cert.pub`, salidas `intrusion-*.raw`, `srdb-1-*.raw`; entrar: `ssh -F ssh_config cs`):
  - **Sin señales de intrusión:** 2 administradores (z4studios y z4studios_d, de 2020), ningún usuario nuevo desde may-2025, registro cerrado, sin contraseñas de aplicación; núcleo y 10 plugins de wordpress.org verifican; en `uploads` solo 6 `index.php` vacíos; registros del 5 al 29-dic: ninguna IP externa pasa de 14 POST a `admin-ajax` al día (las 1.468 de 34.175.123.72 son del propio WordPress), sin marcas de inyección; entradas al panel, solo del equipo (la última, 21-dic). No cubre: antes del 5-dic, plugins de pago, ni una lectura de la BD hecha con pocas peticiones.
  - Versiones: Essential Addons 6.6.2 (→ 6.8.15), Elementor 4.2.4 (→ 4.4.5), Elementor Pro 3.34.0, WP Rocket 3.21.1, Advanced Ads 2.0.20 (→ 2.0.34), WP Activity Log 5.6.3.1 (→ 5.7.0), WooCommerce 10.7.1 (→ 11.4.2). WordPress 6.9.12.
  - **Hallazgo grave: `public_html/Search-Replace-DB/` (v4.1.2, del 29-mar-2023) responde 200 al público** (`index.php` y `srdb.cli.php`; comprobado contra el origen con `z4-url-publica.sh`). Su `.htaccess` solo dice `Options -Indexes`. Nadie la ha pedido del 5 al 29-dic. También está en `staging2.cornersalud.com`. No tocado. Sin comprobar: si precarga los datos de conexión. **Error menor mío:** mi comprobación ejecutó `index.php` sin hacer antes `stat`, y pisó su fecha de último acceso.
  - `authorized_keys2` cambió el 24-dic, 01:36 UTC: ya solo quedan akuario y claudina (las «chat-api», yago y macconian ya no están). Sin confirmar quién lo hizo.
  - «ANTES DE ACTUALIZAR» de Corner Salud (leído con sugerencias): es WooCommerce; probar una compra (transferencia, Bizum, PayPal, tarjeta) y GTM/GA4 (G-C44WRPKJCY, GTM-TXKQ3FT) antes y después; problema apuntado con «Ultimate Addons para Elementor Pro» y con la página 404.
- 03:50-04:07, **vigía `z4-solid-vigia` instalado y funcionando** (commit 2747883 de `claude-config`, sin subir hasta el sync): script, `.service` y `.timer` en `claude-config/agent-hz498/scripts/`; instalado en `~/.local/bin/` y `~/.config/systemd/user/`; temporizador habilitado (cada hora, minuto 43; linger activo). Configuración en `~/.config/z4-solid/` (`vigia.conf`, `webs.txt`, `silencios.txt`); estado en `~/.local/state/z4-solid/`. Ficha fija `/srv/z4-bandeja/20261230-0400-solid-avisos.md`. Primera pasada real: 61 correos, 13 webs, 1.032 fallos abiertos. Mensaje de prueba real enviado al General a las 04:06 (sin mención). `RESUMEN_EXTRA=2026-12-30 09:30`: el primer resumen sale en la pasada de las 09:43.
  - Probado: 93 correos reales de 5 días en 8 pasadas seguidas con estado, más correos inventados (aviso inmediato, envío que falla y reintenta, tope diario, horario, fallo arreglado, silencios, web desconocida, correo basura, buzón ilegible 24 h, otra pasada en marcha, `--seco`, resumen extra). Las pruebas cazaron un fallo de diseño: un «Scheduled site scan report» puede traer solo lo nuevo (somoslievre.com); ahora solo el «Daily Security Digest» cierra fallos y el resto caduca a los 3 días sin salir.
  - Medido con los 5 días reales (25-30 dic): 0 avisos inmediatos; el resumen, 20 líneas.
- 04:07, **consulta a Nuria y Aida programada para las 09:35** (`z4-aviso-programado`, nombre `sinmant-consulta-equipo`): tema «Webs sin mantenimiento · fallos de seguridad [id: 1554]», ficha `/srv/z4-bandeja/20261230-0408-sinmant-fallos-seguridad.md` (dueña, esta sesión: las respuestas llegan aquí). Sin precios y sin escribir a clientes.
- Apuntado en `estado.md` (línea del vigía), `prioridades.md` («Hecho» en su punto) y `errores.md` (el del `stat`, abierto).

- 13:44, **resumen agrupado por web** (commit 0e271d4): Carlos lo pidió en el General a las 12:42 («no lo ordenes por vulnerabilidad, agrúpalo por web»; me lo pasó Zentralita). Probado con los correos reales guardados, instalado, contestado en el General (mensaje 1567) y añadido a la entrada de Agentes IA. El resumen de las 09:43 (mensaje 1557) y la consulta a Nuria y Aida (09:35, mensaje 1556) salieron bien; a las 13:43 ellas no habían contestado.

## Decisiones tomadas con la vía libre (explicadas a Carlos en la lista [3])
- Corner Salud: no actualizo ni cierro `Search-Replace-DB` sin su OK: es VIP, lo acordado era solo lectura, no hay ataque en curso y su protocolo pide probar una compra.
- Vigía: resumen semanal (lunes 09:00) agrupado por plugin + aviso suelto solo por fallo grave nuevo en VIP (máx. 1 al día, 08:30-21:00, al General y no a URGENCIAS). 🔴 = el aviso dice «Unauthenticated». Webs sin mantenimiento e internas, solo recuento. Sin IA. Se ajusta en `~/.config/z4-solid/`.
- Mensaje de prueba de madrugada, sin mención; el primer resumen y la consulta al equipo, a partir de las 09:30.
- base.z4st.com y yesosrubio.myz4.com, como «internas» (sin comprobar qué son: preguntado a Carlos).

## Siguiente paso exacto
1. Comprobar que el resumen de las 09:43 y la consulta de las 09:35 han salido (`journalctl -t z4-solid`, `z4-aviso-programado lista`, `/srv/z4-bandeja/enviados.tsv`).
2. Cuando contesten Nuria y Aida (llega como mensaje de `centralita`), pasárselo a Carlos.
3. Documentado en Drive (04:10, sugerencia): [Agentes IA → Historial general, entrada del vigía](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.60738ma6ly60). **Sin documentar todavía: historial de Corner Salud** (revisión sin señales de intrusión y hallazgo de `Search-Replace-DB`); va en una entrada cuando Carlos decida el cierre. Aviso enviado al chat de la migración (b7894b34) sobre Essential Addons en equipate77 y clubagencias.
4. Con el OK de Carlos: cerrar `Search-Replace-DB`, parche de Corner Salud (firma nueva) y PR.

## Espera a Carlos (lista [3])
- OK para cerrar `Search-Replace-DB` en Corner Salud y staging2, y si se guardan pruebas.
- Firma y hora para el parche de Corner Salud; hora para PR.
- Decidir la regla de mantenimientos (detalle dado en [3]).
- OK a: fila del vigía en la skill `z4-avisos`, línea en `telegram.md` para que las `tg-*` ajusten el vigía, y medida del error del `stat`.
- Qué son base.z4st.com y yesosrubio.myz4.com; por qué otras webs no mandan avisos.
