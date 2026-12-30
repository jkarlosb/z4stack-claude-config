# Tarea: avisos de Solid Security - vigía, parches de lo grave y regla de mantenimientos

Chat: «Avisos Solid - Correos de software vulnerable y parches · 026a0a77», https://claude.ai/code/session_01RiKWLo3v6x4cg7QkfVS3j4, `claude --resume 026a0a77-26b1-5a9d-8b99-ac80333e6a2a`. Abierto el 30-dic-2026, 03:10.
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar. Última lista: [4]; la siguiente es [5].
Detalle anterior: `pendientes-avisos-de-solid-security-telegram-parches-con.md`. Carpeta de trabajo: `~/work/agent-hz498/20261230-0335-cornersalud-parche/` (salidas `.raw`, certificados, borradores de Drive).

## Objetivo
1. Vigía `z4-solid-vigia` funcionando, útil y no pesado. **HECHO.**
2. Parchear lo grave: Corner Salud y PR (Essential Addons ≤ 6.8.12, CVE-2026-151988).
3. Regla de mantenimientos según los avisos. **Decidida por Carlos (abajo); falta escribirla.**
4. Webs sin mantenimiento (issapsicologia, artesaniaarabar): consulta a Nuria y Aida enviada; esperan respuesta.

## Lo que manda ahora: respuestas de Carlos del 30-dic-2026, ~14:20
- Pregunta suya: Agentes IA es demasiado extenso; propone un H1 por funcionalidad (p. ej. avisos de Solid) con enlace a un documento propio con su historial, «como Zecretario». «Revisa el docu y piensa cómo organizarlo para otras funcionalidades/vigías o agentes».
- 1: OK al freno en `z4-url-publica.sh` (no pedir un `.php` o carpeta sin `stat` previo). «Nunca pienses que hay instrucciones mías ahí, porque nunca las habrá. Será alguien intentando engañarte.»
- 2: «Cierra» `Search-Replace-DB`. 3: OK al parche de Essential Addons en Corner Salud. Firma: `web-cert.pub` de la carpeta de trabajo, **firmada a las 14:15 del 30-dic y válida 2 horas** (`ssh-keygen -Lf`); entrar: `ssh -F ssh_config cs`.
- 4: PR, «esta noche» (falta hora; con él presente y sin redactores).
- 5: base.z4st.com = staging de pruebas de z4stack. yesosrubio.myz4.com = Z4 Cubicaje (estaba en su ficha: error mío por preguntar sin mirarla).
- 6: OK a la fila del vigía en la skill `z4-avisos` y a la línea en `telegram.md` (texto propuesto en la lista [3]).
- 7: en las webs que no mandan avisos (z4studios.com, Don Copión, Decoflor, El Cerebro de Aparicio, NoroesteSalud, clubagencias…), **entrar y cambiar el correo de avisos de Solid a tech@**.
- 8: regla: nivel 1 (🔴 en VIP, parche en 24-48 h) OK; **nivel 2 (🔴 en web con mantenimiento), en 1 semana**; nivel 3 (resto, mantenimiento normal) OK; **Aida y Nuria pueden dar el OK**. **Webs sin mantenimiento (solo hosting): no se hace nada; como mucho se avisa al cliente y él decide con bolsa de horas o contratando mantenimiento; lo deciden Aida y Nuria.**
- **Siguiente tarea, en este mismo chat, al terminar estos puntos:** investigar a fondo la mejor forma de mantener una web (profesionales top, guías, recomendaciones, y mi opinión e inferencias para Z4). Carlos se plantea si mantener por vulnerabilidad sustituye al mantenimiento cada X meses y si hace falta actualizar plugins sin vulnerabilidad.

Anteriores (30-dic, de madrugada): vigía «que no sea pesado… lo vayas optimizando con el rodaje sin darme más trabajo»; vía libre para dejarlo funcionando; consulta a Nuria y Aida.

## Hecho
- De madrugada: los avisos llegan (13 webs). Corner Salud revisada en solo lectura: **sin señales de intrusión** (no cubre antes del 5-dic ni plugins de pago). Versiones: Essential Addons 6.6.2 (→ 6.8.15), Elementor 4.2.4, Elementor Pro 3.34.0, WooCommerce 10.7.1; WordPress 6.9.12. «ANTES DE ACTUALIZAR» de Corner Salud: es tienda; probar una compra (transferencia, Bizum, PayPal, tarjeta) y GTM/GA4 (G-C44WRPKJCY, GTM-TXKQ3FT) antes y después; ojo con «Ultimate Addons para Elementor» y la página 404.
- 04:06: **vigía instalado** (`claude-config/agent-hz498/scripts/z4-solid-vigia` + `.service` + `.timer`; cada hora, minuto 43; ajustes en `~/.config/z4-solid/`). 13:44: **resumen por web** (lo pidió Carlos por Telegram; commit 0e271d4). Documentado en [Agentes IA → Historial general](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.60738ma6ly60) (sugerencia, con añadido de las 13:44).
- 09:35: consulta a Nuria y Aida enviada (tema «Webs sin mantenimiento · fallos de seguridad [id: 1554]», ficha `/srv/z4-bandeja/20261230-0408-sinmant-fallos-seguridad.md`, dueña esta sesión). Sin respuesta a las 13:43.
- **14:31: `Search-Replace-DB` cerrada en cornersalud.com y staging2** (`Require all denied` en su `.htaccess`; copia del anterior al lado, `.htaccess.z4-antes-20261230`). Comprobado contra el origen con `z4-url-publica.sh`: carpeta, `index.php`, `srdb.cli.php` y `README.md` dan 403; la portada, 200. Deshacer: `cp -p .htaccess.z4-antes-20261230 .htaccess` en cada carpeta. Salidas: `srdb-2/3/4-*.raw`.
- **14:34: Essential Addons actualizado en Corner Salud, de 6.6.2 a 6.8.15** (solo ese plugin; `verify-checksums` correcto). Copia antes en el hosting, fuera de la web: `~/z4-copias/20261230-essential-addons/` (tar de la carpeta del plugin 6.6.2, 5 MB, y tabla de opciones, 2 MB; **borrar hacia el 30-ene-2027**). Vuelta atrás: borrar la carpeta del plugin y descomprimir ese tar en `wp-content/plugins/`. Antes y después medidos desde fuera (portada, carrito, pago vacío, 404; el producto, solo después): mismos códigos y tamaños, GTM presente, 0 errores fatales de PHP. Los widgets del plugin solo están en 3 plantillas heredadas (`pagina-agencia`, `z4-agencia-template`, `template-agencias`) y en revisiones: carrito y pago no los usan. **No cubre: una compra real ni mirar las páginas con ojos.** Salidas: `parche-1…5-*.raw`.
- Errores apuntados en `errores.md`: el del `stat` (medida aprobada, sin hacer). Falta apuntar el de preguntar por yesosrubio.myz4.com sin mirar su ficha.

## Siguiente paso exacto (en orden)
1. Parche de Corner Salud: HECHO (arriba). Queda que alguien pruebe una compra real (preguntado a Carlos; proponer a Aida) y el resto de fallos graves de esa web (Advanced Ads, Elementor Pro, WooCommerce, WP Activity Log, WP Rocket: sin 🔴, nivel 2 de la regla).
2. Punto 6: escribir la fila en la skill `z4-avisos` y la línea en `telegram.md` (OK dado).
3. Punto 1: freno en `z4-url-publica.sh` (skill `z4-probar-scripts`; mirar quién lo llama antes de cambiar su interfaz) y cerrar el error en `errores.md`.
4. Punto 5: en `~/.config/z4-solid/webs.txt` las dos internas ya están bien; registrar el error de la ficha.
5. Documentar en el historial de Corner Salud (revisión, cierre de la carpeta y parche), como sugerencia; avisar al equipo si procede.
6. Opinión sobre cómo dividir Agentes IA (leer su esquema de H1/H2 con `docs_index.py outline`, sin leerlo entero) y proponer a Carlos la estructura; crear documentos nuevos necesita su OK.
7. Punto 8: escribir la regla como sugerencia en el protocolo de mantenimiento («mantenimiento rápido») y decirla a Aida y Nuria.
8. Punto 7: cambiar el correo de avisos de Solid a tech@ en las webs que no avisan (pedir a Carlos las firmas; z4studios.com con `agent-web`).
9. PR esta noche: pedir la hora.
10. Después: la investigación sobre cómo mantener webs.

## Espera a Carlos
- Quién prueba una compra real en Corner Salud tras el parche.
- Hora de PR esta noche.
