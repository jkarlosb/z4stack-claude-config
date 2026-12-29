# Tarea: documentar los cambios que se quedaron sin apuntar en Drive
Chat «Cerebro de Zerebro - Medir tareas sin documentar en Drive · 2e095d6f», https://claude.ai/code/session_01RiKWLjLKDTpnEvv7ZbWNSg, `claude --resume 2e095d6f-26e4-52dd-8124-d2817b2455c1`. Creado el 28-dic-2026; al día el 29-dic, 13:2x.

**Objetivo:** que ningún cambio en un servidor o una web se quede sin rastro en Drive.
**Alcance:** los 4 huecos medidos el 27-dic, la regla para que no se repita y la segunda medida.

## Aprobado por Carlos
- 28-dic, lista [1]: documentar los 4 cambios; sin hook de cierre general por ahora y repetir la medida el 10-ene-2027; regla si Drive falla; skill `z4-documentar`, con el recorte del global (no crearla antes).
- 29-dic, lista [2]: «1. OK 2. OK 3. OK 4. [certificado de root de z4studios-com-hz455] 5. OK, pero si pasa eso, debes insistirme en ese mismo chat hasta que lo consigamos». (1 = sugerencias aceptadas; 2 = tachar contraseñas; 3 = dejar `memory_limit=-1`; 5 = texto de la regla.)

## Hecho
- 28-dic: [staging-hz499](https://docs.google.com/document/d/1vUOxaM31luQRZmC9eXhtAg7JsOFPkOkkH9m5RfZCI6U/edit?tab=t.0#heading=h.q9085xc5jxpw), [z4studios-com-hz455](https://docs.google.com/document/d/1Vqnx6rYYz3pYUHXPTNcvDStk4iK35OlV-d-QlMhRgbg/edit?tab=t.0#heading=h.3hjt7w2qhq9r), [somoslievre](https://docs.google.com/document/d/1xqxar3G_7XuGCvobxpn5U7JBUu7KJaZaT4PVoxu3uDk/edit?tab=t.0#heading=h.j1immi581r6f) y la medida en Agentes IA. Scripts reutilizables (`agent-hz498/20261227-medir-documentar/LEEME.md`) y aviso del 10-ene, 10:13.
- 29-dic: [foros](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit?tab=t.0#heading=h.jitysllnmbnu); 8 líneas con contraseñas tachadas como sugerencia en ese documento; llave de Maka y dos temporales fuera de z4studios-com-hz455 (copia en `/root/z4-llave-maka-root-20261229/`); regla en la skill `z4-google-docs`; «Resuelto» en las entradas de z4studios-com-hz455 y Agentes IA.
- 29-dic, error mío: 7 caracteres de 3 contraseñas de MySQL de los foros salieron en la salida del chat (`errores.md`).

## Cerrada (29-dic-2026, 13:4x)
Respuesta de Carlos a [3]: «1. No hace falta… Apuntalo para no volver a preguntarmelo» (hook que tape claves, descartado: `errores.md`); «2. OK» (sugerencias de contraseñas); «3. Sin cambiar». Los foros no son prioridad (`prioridades.md`).
Queda solo la medida del 10-ene-2027, en un chat nuevo (el aviso trae el mensaje).
