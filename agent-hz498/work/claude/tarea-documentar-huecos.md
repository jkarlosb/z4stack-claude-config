# Tarea: documentar los cambios que se quedaron sin apuntar en Drive
Chat «Cerebro de Zerebro - Medir tareas sin documentar en Drive · 2e095d6f», https://claude.ai/code/session_01RiKWLjLKDTpnEvv7ZbWNSg, `claude --resume 2e095d6f-26e4-52dd-8124-d2817b2455c1`. Creado el 28-dic-2026.

**Objetivo:** que ningún cambio en un servidor o una web se quede sin rastro en Drive.
**Alcance:** los 4 huecos medidos el 27-dic (pendientes → «Todo pasa por protocolos…», «Medido (27-dic…)»), la regla para que no se repita y la segunda medida. En los servidores, solo lectura.

## Aprobado por Carlos (28-dic: «1. Sí 2. Sí 3. Ok, hacemos lo que dices 4. Ok 5. Ok a tu recomendación»)
1. Documentar los cambios del 18-dic en foros-hz470, en Red de foros y blogs. Si vuelve a dar «Permission denied», Carlos acepta las sugerencias del 6, 8 y 9-dic.
2. Una entrada corta para staging-hz499 (14-dic), z4studios-com-hz455 (14-dic) y pr-somoslievre-com-hz475 (19-dic).
3. Sin hook de cierre general por ahora; repetir la medida el 10-ene-2027 con el mismo script.
4. Regla: escritura en Drive que falla, o tarea que se para sin documentar → a pendientes en ese momento. OK a la idea; falta enseñarle texto, diff y sitio.
5. Skill `z4-documentar`: se decide con el recorte del global del 29-dic. No crearla ahora.

## Hecho
- 27-dic: medida y scripts en `~/work/agent-hz498/20261227-medir-documentar/`.
- 28-dic, 00:58, comprobado en lectura: los 8 foros con `z4-mpm.conf` y su COPY, copia `Dockerfile.20261218`, los 8 en 200 y `/report.php` de ipadforos con desafío; en staging no quedan los restos; en somoslievre, 1,4 GB en `~/z4-updraft-somoslievre.com` y `updraft_dir` apuntando ahí; en hz455 sigue el `.tsv` de huellas (el script de /root no se ve sin root).

- 28-dic: entradas escritas como sugerencia y comprobadas: [staging-hz499](https://docs.google.com/document/d/1vUOxaM31luQRZmC9eXhtAg7JsOFPkOkkH9m5RfZCI6U/edit?tab=t.0#heading=h.q9085xc5jxpw), [z4studios-com-hz455](https://docs.google.com/document/d/1Vqnx6rYYz3pYUHXPTNcvDStk4iK35OlV-d-QlMhRgbg/edit?tab=t.0#heading=h.3hjt7w2qhq9r), [somoslievre](https://docs.google.com/document/d/1xqxar3G_7XuGCvobxpn5U7JBUu7KJaZaT4PVoxu3uDk/edit?tab=t.0#heading=h.j1immi581r6f) y la medida en Agentes IA. Foros: «Permission denied»; entrada en `~/work/foros-hz470/20261218-1209-caida-ipad-foros/entrada-drive.md`.
- 28-dic: scripts de la medida reutilizables (`LEEME.md`; probados: repiten 31/8 y 101/26) y aviso del 10-ene, 10:13 (`z4-aviso-programado quitar medir-documentar-20270110` lo quita).

## Siguiente paso
Cuando Carlos acepte las sugerencias de los foros: escribir `entrada-drive.md` (foros-hz470 → pendiente 25) y quitar el punto de «Esperando a Carlos» del estado. Con su OK, la regla en la skill `z4-google-docs`.

## Espera a Carlos (último «Qué necesito de ti»: [2])
Aceptar las sugerencias de los foros; OK a la regla; contraseñas del documento de los foros; `memory_limit=-1`; root de z4studios-com-hz455 para quitar la llave de Maka y los temporales.
