# Propuesta: recortar el CLAUDE.md global (7-dic-2026, para verla con Carlos sección a sección)

## Medida de nuevo el 14-dic-2026 (manda sobre lo del 7-dic de más abajo)
Sesión «Limpieza del cerebro CLAUDE», https://claude.ai/code/session_01RiKWLneQVV9owNkos27dEu, id local ec0a1a9f-1893-5896-8ab6-7f22a57d91f6. **OK de Carlos (14-dic) a hacer el recorte «paso a paso y con contexto, despacio y bien para no perjudicar nada, sino mejorarlo», «con mucho cuidado».** Empezar por procedimientos y anécdotas; lo de mover datos (p. ej. VIP) se decide al ver el resultado.
- **Tamaño:** 57.285 bytes, 56.254 caracteres, unas 245 líneas (el 7-dic: 34.771 bytes). Aviso oficial a partir de 40.000 caracteres → hay que quitar unos 16.300 (−29 %). La recomendación oficial es menos de 200 líneas: «Longer files consume more context and reduce adherence» (https://code.claude.com/docs/en/memory).
- **Por sección (bytes):** Filosofía 1.951 · A 3.013 · B 227 · C 2.147 · D 5.792 · E 2.014 · F 2.587 · G 384 · H 6.913 · I 1.060 · J 1.991 · K 169 · L 2.605 · M 777 · N 7.869 · O 10.215 · P 7.571. Párrafos más grandes: P «Guardar el estado» 3.284; D «Vía libre» 1.998; N «Fecha y autor» 1.899; N «diagramas» 1.863; O «VIP» 1.677; H «Inyección» 1.331.
- **Anécdotas fechadas** del tipo «(7-dic-2026: …)»: 42, con 4.441 caracteres. Dejar solo la fecha ahorra unos 3.500.
- **Estimación:** procedimientos fuera (M, imágenes y chip de N, Yago al protocolo de alta, cifras del plan, z4-drive, ssh-agent, explicación de compactar) unos 7.500, más las anécdotas unos 3.500: **unos 11.000 → queda en unos 45.000**. Para bajar de 40.000 hay que mover también datos.
- **Mecanismo, cambio frente al 7-dic** (docs oficiales, leídas el 14-dic): los **imports `@ruta` no sirven**, porque se cargan siempre con el CLAUDE.md («don't reduce its context cost»). Lo que sí sirve: **skills personales** en `~/.claude/skills/<nombre>/SKILL.md` (se cargan siempre el nombre y la descripción, y el cuerpo «loads only when it's used»; Claude la usa sola según la descripción; `disable-model-invocation: true` hace que solo se dispare con `/nombre`; la descripción se corta a 1.536 caracteres; https://code.claude.com/docs/en/skills). Otra opción: `.claude/rules/` con `paths`, que solo carga al tocar ciertos ficheros (sirve poco aquí). Las skills personales no valen en sesiones cloud ni Cowork; las nuestras corren en agent-hz498, así que valen.
- **Hoy no hay skills personales** (`~/.claude/skills/` solo tiene `synced`, las de claude.ai) y **`sync.sh` no las respalda** (solo `global/CLAUDE.md` y `global/settings.json`).

### Paso 1 propuesto (a preguntar a Carlos en la sesión nueva; nada aplicado)
1. **Decisión A, el mecanismo:** skills personales en lugar de la carpeta `procedimientos/` del 7-dic. Recomendado, porque es el mecanismo oficial y Claude las carga solo, sin depender de que se acuerde de leer un fichero. Requiere que `sync.sh` respalde `~/.claude/skills/` en `global/skills/`; es un cambio en `sync.sh`, que comparten todos los servidores. **Tipo: reversible:** `git revert` y borrar la skill.
2. **Piloto con la sección M** (recuperar chats con tmux, 777 bytes, la que menos riesgo tiene): skill `z4-recuperar-chat` con el texto movido tal cual; en el global queda una línea. Prueba: en una sesión nueva, «recupera la conversación X» tiene que cargar la skill (se ve en la salida). Si funciona, se sigue sección a sección (N, L, F, D, O, P), con diff y OK en cada una y midiendo después de cada paso.
3. ~~**Anécdotas:** enseñar la lista de las 42 de una vez (antes → después) para un solo OK.~~ **Descartado por Carlos (15-dic-2026): las anécdotas se quedan en el global** (son el porqué de cada regla y fuera no se volverían a leer). Regla nueva en el global, sección P: «Recortar o mover lo que ya está en las instrucciones…». No volver a proponerlo.
4. Al terminar: volver a medir y, en una semana, comparar el gasto con `z4-coste-claude.py`.

## Por qué
- El global se manda entero en cada mensaje. Hoy ocupa 34.771 bytes, unos 13.400 tokens por llamada. Con la medida del 5-dic (10 KB ≈ 2 $/semana a precio de API) son unos 7 $/semana, solo por este fichero.
- Además del dinero, cuanto más largo es, más se diluyen las reglas importantes entre procedimientos que solo hacen falta de vez en cuando.
- Idea: en el global se quedan las **reglas** (qué hacer y por qué, en una o dos líneas). Los **procedimientos** (cómo se hace algo paso a paso: comandos, JSON, rutas) pasan a ficheros en `claude-config/global/procedimientos/`, que Claude lee solo cuando va a hacer esa tarea. En el global queda una línea-disparador: «Antes de X, lee Y».
- Riesgo: que Claude no lea el procedimiento y lo haga mal. Mitigación: el disparador nombra la situación concreta («antes de escribir en un Google Doc…») y lo mecánico ya está en scripts (`z4-gdocs-entrada.py`), que no dependen de que Claude se acuerde.
- Objetivo: bajar a unos 18-20 KB (−45 %, unos 6.000 tokens menos por llamada, unos 3 $/semana). Sin quitar ninguna regla: solo se mueve texto.

## Medida por sección (bytes, % del total)
| Sección | Bytes | % | Propuesta | Queda aprox. |
|---|---|---|---|---|
| A Comportamiento | 2.550 + regla nueva | 7 % | Se queda; la regla de tareas programadas se acorta | 2.300 |
| B, G, K | 780 | 2 % | Se quedan | 780 |
| C Contexto | 1.300 | 4 % | Se queda; los ejemplos con fecha, a una línea | 1.000 |
| D Entender antes de actuar | 3.400 | 10 % | Se queda la vía libre entera; las cifras del plan Pro/Max salen a un fichero | 2.700 |
| E Razonamiento | 1.300 | 4 % | Se queda | 1.300 |
| F Fuentes y conectores | 1.450 | 4 % | Detalles de cuentas de conectores y `z4-drive.sh` → `procedimientos/conectores.md` | 500 |
| H Seguridad | 1.600 | 5 % | Se queda | 1.600 |
| I Precisión | 1.050 | 3 % | Se queda | 1.050 |
| J Formato | 1.570 | 5 % | Se queda | 1.570 |
| L Git | 2.260 + push desde el Mac | 7 % | Se queda lo de la regla; la receta del `ssh-agent` → procedimiento | 1.700 |
| M Recuperar conversaciones | 780 | 2 % | Entero → `procedimientos/remote-control.md` (solo se usa al recuperar un chat) | 100 |
| N Documentos | 5.800 | 17 % | Reglas (sugerir, morado, fecha y autor, edición directa por OK) se quedan; chip de fecha, imágenes en 4 pasos y lectura barata → `procedimientos/google-docs.md` | 1.800 |
| O Documentación de clientes | 5.000 | 15 % | «Dónde va cada cosa», «un solo sitio» y «Resumen al final» se quedan; la comprobación de Yago/macconian → protocolo de alta (va con cada servidor nuevo) | 3.200 |
| P Servidores y estado | 5.800 | 17 % | Criterios de dónde guardar, relevo y `sync.sh` se quedan; la explicación de cuándo compactar se acorta | 3.500 |

## Caso por caso (para verlo despacio)
1. **M (recuperar chats con tmux):** es un procedimiento de 5 líneas que solo se usa cuando pides recuperar un chat. Sale entero; en el global queda: «Para recuperar o desarchivar una conversación, lee `procedimientos/remote-control.md`». Riesgo bajo: lo pides tú, con esas palabras.
2. **N (Google Docs):** es lo más grande. Se queda lo que decide *qué* se escribe y *cómo se ve* (sugerencia o edición directa, morado, fecha y autor, resumen al final). Sale lo que dice *cómo se hace con la API* (JSON del chip de fecha, pasos para insertar imágenes, `read_doc` frente a `read_file_content`), que además ya lo hace en gran parte `z4-gdocs-entrada.py`. Riesgo medio: si Claude escribe en un Doc sin leer el procedimiento puede fallar el formato. Mitigación: «Antes de escribir en un Doc, lee `procedimientos/google-docs.md`» y el script.
3. **O (clientes):** la comprobación de Yago y la huella de su llave es una tarea de alta de servidor, no una regla de conducta: va al protocolo de alta (donde ya está lo de bloquear `ubuntu`). La lista de documentos comunes (protocolo, z4stack, Agentes IA…) se queda: se usa a menudo.
4. **P (estado):** los cuatro criterios de dónde guardar y el relevo sin preguntas se quedan. Las cifras de coste del CLAUDE.md y la explicación larga de cuándo compactar se resumen en dos líneas con enlace a la entrada de Agentes IA del 5-dic.
5. **D (cifras del plan):** las cifras de Pro/Max (260 $/semana, 30 $ por ventana de 5 h…) son datos, no reglas: cambian con el plan. Van a un fichero; en el global queda «si no sabes qué plan tengo, pregúntamelo; las cifras, en …».
6. **F (conectores):** «Gmail es `z4agente@`, Drive es `agent-claudina@`» se queda en una línea cada uno; la explicación de `z4-drive.sh` y la cuenta de servicio va a `procedimientos/conectores.md`, con el disparador «antes de usar `z4-drive.sh -c`».
7. **L (git):** se queda todo lo que es regla (commits pequeños, nunca `git add .`, push solo con OK, push desde el Mac). La receta de `ssh-agent -t 15m` sale a procedimiento con disparador «push con una clave con frase».

## Cómo se haría
1. Carlos aprueba (o cambia) cada caso de la lista.
2. Se crean los ficheros de `procedimientos/` con el texto movido **tal cual**, sin reescribirlo.
3. Se edita el global con Edit (nunca copiando un borrador encima) y se enseña el diff.
4. `sync.sh` (lo comparten todos los servidores: hoy solo hay Claude en agent-hz498).
5. Medir otra vez el tamaño y, en una semana, comparar el gasto con `z4-coste-claude.py`.
