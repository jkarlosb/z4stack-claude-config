# Tarea: nueva forma de trabajar (un chat por tarea, compactar en vez de relevo, cerebro ordenado)

Chat: «Forma de trabajar - relevos, formato y autonomía · 5f08a294», https://claude.ai/code/session_01RiKWLjNyU7mPHgVJt32eTh (`claude --resume 5f08a294-ec14-5688-a427-abd31a69fa05`). Actualizado: 19-dic-2026, 21:43. Fichero de tarea del piloto: se relee entero tras cada compactación. Último «Qué necesito de ti» usado: [9].

## Objetivo
Que Carlos trabaje con un chat por tarea, sin perder el objetivo ni información, con menos preguntas de organización y con un cerebro (CLAUDE.md, skills, pendientes) más corto y sin contradicciones.

## Alcance
- Dentro: reglas de formato y autonomía; ficheros de tarea y hook que los devuelve tras compactar; ventana de compactación de todos los chats; versión de Claude Code y avisos de versión; aviso de contexto; sacar el Estado del CLAUDE.md de work; partir `pendientes.md`; armonizar reglas sustituidas; estructura A.
- Fuera: el trabajo de fondo de cada chat cerrado (en pendientes) y la limpieza del global (29-dic).

## Aprobado por Carlos (19-dic-2026)
- Respuestas por bloques (global, J). En organización, GitHub y documentación: hacer y contarlo; nunca perder información ni pisar lo de otros; OK antes de eliminar (global, D).
- Piloto «una tarea = un chat = un fichero de tarea». Relevo solo al cambiar de tarea o si el chat se tuerce.
- Contradicciones: preguntar y arreglar (C). Bien antes que rápido (D). Filosofía «Las dos, bien hechas» (global).
- Estructura A (global = cómo trabaja Claude; work = solo agent-hz498, sin Estado). C, tras el piloto si acaso.
- Modelo: Fable 5.2 alto desde las 21:35 (Opus 5.5 de 20:50 a 21:35), decisión suya.
- 21:36: cada cambio de instrucciones se le enseña con su diff y el porqué del sitio (global, D); lo que puede lanzar mientras lee (`/compact`, modelo), lo primero del mensaje (global, J).
- Ventana de 400k para todo: chats de la app y tareas de Telegram. Zentralita (150k) no se ha tocado ni se ha pedido: decírselo.
- «Hazlo bien, no rápido: plan antes de tocar nada que necesite root o reinicio, y prueba cada cosa antes de darla por hecha.»
- qn4 (20:04 dentro de un `/compact`; reenviado 20:09): compactación en reposo = C, «pero nos aseguramos que los autocompacts sean antes de estar 1h sin estar delante… mira si eso se puede»; reinicio: «OK, hazlo… hazlo ya»; los 11 chats, archivados por él.

## Encargo de las 19:2x: estado de cada punto
1. **Chats de la app a 400k: hecho y probado (19:32).** `"autoCompactWindow": 400000` en `~/.claude/settings.json` (deshacer: quitar la línea). No lo cogen los chats ya abiertos. Falta verlo en vivo: un chat de la app compactándose solo hacia 367k.
2. **Telegram a 400k: HECHO (21:24).** Carlos instaló b34c0fa1fb8703a76b5adbfae30f57168a933639 (Zentralita confirmó antes que no tenía reglas sin subir); comprobado: `commit-instalado`, `/usr/local/bin/z4-tarea` igual al commit (`VENTANA=400000`), Zentralita arrancada a las 21:24:02. Las `tg-*` ya abiertas siguen a 275k hasta reabrirse; falta ver la primera nueva (`CLAUDE_CODE_AUTO_COMPACT_WINDOW=400000` en su proceso). Textos cambiados: Compact instructions de work y skill `z4-recuperar-chat`; el «relevo a partir de los 275k» del global P va con la armonización.
3. **Compactar antes de 1 h parado (condición de Carlos a la C): investigado (20:25).** Doc oficial (subagente, 19-dic): no hay forma documentada de lanzar `/compact` desde un hook, un mensaje programado ni un prompt de SDK (la página de costes dice hacerlo a mano antes de irse); la compactación en reposo existe con 200k o más (`CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`, suelo 100k), cerca de 1 h parado y caché de 1 h, pero la doc no dice si vale en chats servidos por `claude remote-control`; medido con la 2.1.332: 0 de 163. Propuesta: (i) aviso de contexto nuevo: con 200k o más, la última línea de la respuesta le recuerda «si vas a tardar más de 1 h, `/compact` antes de irte»; (ii) medir con el script 5, unos días después del reinicio, si la 2.1.352 compacta en reposo los chats servidos; (iii) automático de verdad, solo con la opción A (sesiones de terminal `--rc`), a decidir con esos datos.
4. **Reinicio del servidor de sesiones: HECHO (21:04) y comprobado (21:08).** Servidor 2.1.352 (pid 2975698); los chats vuelven al escribirles. Script `claude-config/agent-hz498/scripts/z4-claude-rc-reinicio` (`--seco` y `--real`; guarda y vuelta atrás en su cabecera). Cada reinicio crea un chat vacío: archivable. Detalle: Agentes IA, #heading=h.yfobjy51tq8x; registro en `~/.local/state/z4/claude-rc-reinicio-20261219-202728-real-2963327.log`.
5. **Vigía de versiones: hecho y probado dos veces; temporizador SIN activar (espera el OK de Carlos al formato del 2.º chat).** `claude-config/agent-hz498/scripts/z4-claude-version-vigia` (+ `.service` y `.timer`, 11:37 y 19:37; commits 239d1f5 y ad3c8ee). Compara la instalada con la última avisada (`~/.local/state/z4/claude-version-avisada`, hoy 2.1.352) y con la del servidor; con versión nueva abre un chat (tmux `-L z4-version`, Opus 5.5 alto, título con id por `--session-id`) que lee el CHANGELOG y cuenta lo importante primero, con recomendación; servidor viejo 3 días: chat corto; cierra sus procesos a los 3 días. 1.ª prueba (21:26, aeab08f1): Carlos la rechazó (sin título, preguntó los 150k de Zentralita, inventario sin recomendaciones). 2.ª (21:38): «Claude Code 2.1.352 - novedades · 36aa8681», https://claude.ai/code/session_01RiKWLn37x5GF484tF3u3Tt, con el formato nuevo. Su hallazgo, sin comprobar por mí: desde la 2.1.347 `/remote-control <nombre>` manda el nombre como mensaje, y `z4-tarea` (línea 150) lo usa al reconectar una `tg-*`; ese chat le pregunta a Carlos si lo arregla. Activar: copiar a `~/.local/bin` y las unidades a `~/.config/systemd/user`, `daemon-reload` y `enable --now` del `.timer`.
- Hecho: (a) documentado en Agentes IA (abajo); (c) los 11 chats, archivados por Carlos (Claude no puede: «elevated_session_untrusted_device»; no reintentar); (d) purga de Cloudflare hecha por Carlos y comprobada (19:31), excepción en la regla H; (e) IAP: parche ya, en su chat (78975076, Opus 5.5; no archivar).
- Novedades 2.1.333-2.1.352 (CHANGELOG de GitHub, leído por un subagente; citas cortadas a 125 caracteres; ya enviado a Carlos): nada que nos rompa (sin `CLAUDE_CONFIG_DIR`, sin sandbox; las `tg-*` ya van en la 2.1.352 desde el 18-dic). A favor: «auto» a 400k (2.1.334); el servidor ya no reabre sesiones archivadas al arrancar (2.1.348); una sesión retomada no repite una orden cortada (2.1.349); los transcripts no crecen gigas al compactar ni se pierde conversación al retomar (2.1.352); tras compactar ya no se le dice a Claude que siga sin preguntar (2.1.347). Cambia: tras compactar no se readjuntan ficheros subidos, descargas ni resultados guardados (2.1.333).

## Datos medidos (corregidos el 19-dic)
- 54 compactaciones en 14 días: 49 de `tg-*` (ventana 275k − 33k de búfer = 242k; en reposo a los 55 min con más de 200k) y 5 de chats abiertos en la app (2 a mano; 3 automáticas mientras corrían en terminal). Servidos por la app: 0 automáticas; 31 chats pasaron de 300k. Script: `5-compactaciones-por-tipo.py`.
- Arranque de un chat: 107k (CLAUDE.md 36,7k; herramientas 56,5k; skills 8,4k). Compactar, 0,9 $; relevo, 2,6 $; retomar tras 1 h, 1,06 $ de mediana.
- `z4-aviso-contexto`: solo avisa; instalado a 200k y dice «relevo»; el primer mensaje tras un `/compact` da la cifra vieja (dijo 427k con el chat recién compactado).
- `/compact <texto>`: el texto son instrucciones para el resumen, no un mensaje; al terminar no hay turno (Carlos tuvo que reenviar sus respuestas). Este chat: 428.896 tokens antes del `/compact` de las 20:04, que tardó 2 min 26 s.
- Los transcripts no se borran solos (`cleanupPeriodDays` 36500). `/tmp` es memoria: borradores de los chats viejos, en `~/work/borradores-chats-20261219/`.
- Chats archivados el 19-dic (ids locales): a85a7635, 15f2ddc9, eba9f5e8, 3200e085, 88b68170, 86f36f30, 99427924, 971cf3cd, 3ca24a92, 5135d32f y 9bed7f2c. Lo vivo de cada uno, en su bloque de pendientes; de Claude queda documentar `z4-hook-horas` (3200e085). Volver a uno: skill `z4-recuperar-chat`.

## Siguiente paso exacto
1. Con el OK de Carlos al 2.º chat de prueba: activar el temporizador del vigía y comprobarlo (`systemctl --user list-timers`).
2. Paquete único para root: hook `SessionStart` (`compact`) que devuelve el fichero de tarea del chat, y `z4-aviso-contexto` nuevo (umbral ligado a la ventana, sin cifra vieja tras compactar, sin «relevo», recordatorio de `/compact` antes de una pausa larga).
3. Sugerencia en Cultura de empresa («Las dos, bien hechas»). Estado a `.claude/estado.md` y partir `pendientes.md`. Armonizar reglas (también `z4-apuntar-regla`, que aún dice «espero el OK») y reescribir `z4-relevo`. El global mide 64.497 caracteres (47.923 el 15-dic).
4. Lista de prioridades para Carlos: a qué chat empezar y con qué primer mensaje. Volver a medir a las dos semanas.

## Documentación en Drive (se revisa al cerrar cada paso; regla O del global)
- Escritas como sugerencia el 19-dic, 19:40 (comprobado por el subagente, que releyó los dos documentos): Agentes IA, «Nueva forma de trabajar con Claude: un chat por tarea, compactar en vez de relevo y ventana de 400k» (https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.ufgi6o98dfoz) y entrada corta en agent-hz498 con enlace (https://docs.google.com/document/d/1bTOruymQKUkge2nZ1WUw-1mAf6yYc1b2fRK2iVbyKa4/edit?tab=t.0#heading=h.9rr9nyjlm4ez). En Agentes IA hay 15 entradas sin aceptar.
- Añadidos en Agentes IA: reinicio (#heading=h.yfobjy51tq8x, 21:10) y Telegram a 400k + vigía (subagente, 21:4x; texto en el scratchpad `doc/anadido-agentes-ia-3.md`; ver que entró). Falta: hook y sugerencia en Cultura de empresa.

## Aparcado
- Estructura C. `/doctor prompt-audit` tras armonizar. `sync.sh --trozos` lista como «sin subir» commits ya subidos (cuenta por hash): mejorarlo.
