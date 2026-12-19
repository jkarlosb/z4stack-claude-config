# Tarea: nueva forma de trabajar (un chat por tarea, compactar en vez de relevo, cerebro ordenado)

Chat: «Forma de trabajar - relevos, formato y autonomía · 5f08a294», https://claude.ai/code/session_01RiKWLjNyU7mPHgVJt32eTh (`claude --resume 5f08a294-ec14-5688-a427-abd31a69fa05`). Actualizado: 19-dic-2026, 22:49. Fichero de tarea del piloto: se relee entero tras cada compactación. Último «Qué necesito de ti» usado: [12].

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

## Hecho el 19-dic (detalle: Agentes IA, entrada #heading=h.ufgi6o98dfoz y sus 4 añadidos; texto anterior de esta sección, en pendientes, línea «movido aquí» de las 22:03)
1. Chats de la app a 400k (`autoCompactWindow` en `~/.claude/settings.json`). Falta ver uno compactándose solo hacia 367k.
2. Tareas de Telegram a 400k (b34c0fa, instalado 21:24). Falta ver la primera `tg-*` nueva con `CLAUDE_CODE_AUTO_COMPACT_WINDOW=400000`.
3. Compactar antes de 1 h parado: no se puede lanzar `/compact` desde un hook; lo cubre el aviso nuevo (punto 6). Falta medir con el script 5 si la 2.1.352 compacta en reposo los chats de la app.
4. Servidor de sesiones en la 2.1.352 (21:04; `z4-claude-rc-reinicio`).
5. Vigía de versiones ACTIVADO (21:49; `z4-claude-version-vigia`, copia en `~/.local/bin`, temporizador 11:37 y 19:37; apagar: `systemctl --user disable --now z4-claude-version-vigia.timer`). Su hallazgo sobre `z4-tarea` y `/remote-control` está en pendientes, bloque «Claude Code 2.1.352: revisar más a fondo…» (Carlos, 21:45: «más adelante»).
6. Hooks INSTALADOS por Carlos (21:56) y comprobados (21:58): `z4-tarea-fichero` (devuelve este fichero tras compactar; entran 9.500 caracteres) y `z4-aviso-contexto` nuevo (con 200k o más, última línea «Contexto: ~Nk. Si vas a tardar más de 1 h en volver, envía /compact antes de irte.»). Copia congelada y vuelta atrás: `/usr/local/sbin/z4/hooks-chat-20261219/`. Falta ver una compactación automática en este chat. Visto de paso: `z4-titulo-id` pide `set_session_title` también en chats de terminal que no la tienen (apuntar).
7. Añadidos 3 y 4 en Agentes IA (#heading=h.a3198wrtclxp y #heading=h.gpcmgvtq3ccv, sugerencia). Cultura de empresa: H2 nuevo «Las dos, bien hechas» en «Cómo decidimos» (https://docs.google.com/document/d/1V2FYSlj8zvG9xZH-n26gWJt9yxqG4skjQyLtn0torHY/edit?tab=t.0#heading=h.pk4tr6cfifwl, sugerencia, 22:01); allí hay otra sugerencia ajena sin aceptar en «Reglas → Asegurarse», misma idea en una línea.
8. **Estado movido (22:03):** de `~/work/CLAUDE.md` a `.claude/estado.md`, tal cual (22 líneas cotejadas; CLAUDE.md de work, de 23.859 a 10.963 caracteres; copia de antes en el scratchpad `work-CLAUDE-antes-*.md`).
- Otros: los 11 chats, archivados por Carlos; purga de Cloudflare comprobada; IAP en su chat (78975076).

## Vía libre reglas Z4 (Carlos, 21:57: «Continua via libre reglas z4»)
Objetivo leído por mí: terminar lo que queda de esta tarea en agent-hz498. Eliminar algo sigue necesitando su OK. Al terminar: resumen, lo documentado y las dudas aplazadas.

## Armonización de reglas: HECHA y subida (22:06; commit 501d541 de claude-config; copias de antes en el scratchpad `armonizar/`)
- Global: L (commit sin esperar OK), N (regla de escritura: decido y enseño), O (documentar y contarlo), P (dónde guardar, `z4-apuntar-regla`, `--si` sin OK, Estado de work en `estado.md` y párrafo «Un chat por tarea, guardar el estado y relevo», sin los 275k). Cada texto conserva lo anterior como historia («antes: …»).
- `~/work/CLAUDE.md` «Respaldo»; skills `z4-apuntar-regla`, `z4-google-docs`, `z4-incidente` (paso 4) y `z4-relevo` (reescrita; las anécdotas fechadas siguen todas).
- Sin tocar a propósito: «idea tuya → propón y espera OK» (P), conflicto de `global/`, edición directa «previo OK» (N), los «Nunca». El global mide 66.384 caracteres (limpieza: 29-dic).
- Diffs enseñados a Carlos en la respuesta de las 22:08 (lista [11]). Añadido 5 en Agentes IA: #heading=h.6kaksteemtkd (sugerencia, 22:07).

## Partir `pendientes.md` (462 KB, 44 bloques): NO hecho, tiene dependientes
- `/usr/local/bin/z4-pendientes` (root; Zentralita: `ver`, `buscar`, `apuntar`) solo lee `pendientes.md` («una sola lista», Carlos, 9-dic). Otros chats escriben en él (21:45, el del vigía).
- Plan: (1) cambiar `z4-pendientes` (repo `telegram/`) para leer también `.claude/pendientes-*.md`, y `sync.sh --pendientes` para aceptarlos; (2) instalarlo Carlos con `z4-tg-instalar`; (3) después, script que reparte por frentes (ficheros planos `pendientes-<frente>.md`, índice en `pendientes.md` con el título de cada bloque, recuento de bytes cuadrado). Enseñárselo a Carlos antes de repartir.

## Datos medidos (corregidos el 19-dic)
- 54 compactaciones en 14 días: 49 de `tg-*` (ventana 275k − 33k de búfer = 242k; en reposo a los 55 min con más de 200k) y 5 de chats abiertos en la app (2 a mano; 3 automáticas mientras corrían en terminal). Servidos por la app: 0 automáticas; 31 chats pasaron de 300k. Script: `5-compactaciones-por-tipo.py`.
- Arranque de un chat: 107k (CLAUDE.md 36,7k; herramientas 56,5k; skills 8,4k). Compactar, 0,9 $; relevo, 2,6 $; retomar tras 1 h, 1,06 $ de mediana.
- Los transcripts no se borran solos (`cleanupPeriodDays` 36500). `/tmp` es memoria: borradores de los chats viejos, en `~/work/borradores-chats-20261219/`.
- Chats archivados el 19-dic (ids locales): a85a7635, 15f2ddc9, eba9f5e8, 3200e085, 88b68170, 86f36f30, 99427924, 971cf3cd, 3ca24a92, 5135d32f y 9bed7f2c. Lo vivo de cada uno, en su bloque de pendientes; de Claude queda documentar `z4-hook-horas` (3200e085). Volver a uno: skill `z4-recuperar-chat`.

## Siguiente paso exacto (encargo de Carlos de las 22:49, respuesta a la [11])
- Carlos, qn11: (1) `pendientes.md`: **B, «tengo dudas, lo decidimos más adelante»** (no partir; no tocar `z4-pendientes`). (2) «Lo de IAP ya se ha hecho, ¿no lo has leído? Si no lo ves será porque algo hemos hecho mal.» **Error mío:** recomendé empezar por «IAP parches» sin leer su fichero de tarea ni su bloque; va lo primero de la respuesta, con el dato de dónde consta (o no) que está hecho.
- **Encargo: «Lee todos los pendientes, no te dejes nada y dime lista por orden de prioridad y si no aciertas yo te corrijo».** Cómo: subagentes en paralelo, cada uno lee enteros sus bloques de `~/work/.claude/pendientes.md` (44 bloques `## `, 462 KB) y los `pendientes.md` de las carpetas de servidor, más `estado.md` y los `tarea-*.md`; devuelven por bloque: abierto/cerrado/espera a Carlos, qué falta, quién espera, fechas y riesgo. Yo cuadro recuentos (bloques de cada fuente frente a la lista) y ordeno por: seguridad o caída en web VIP, puntos únicos de fallo, clientes o equipo esperando, lo que Carlos marcó prioridad, resto. Resultados de los subagentes: scratchpad `prioridades/`. Respuesta: lista [12].
- 23:03: lista [12] entregada (lectores en el scratchpad `prioridades/`; 3 de 8 los cortó Carlos por coste, cubiertos por mí en vista recortada). IAP: error contado; línea añadida en `estado.md`. Títulos de Docs: plan en pendientes, espera OK. Carlos pide gastar menos: Opus 5.5 y sin subagentes salvo que lo pida.
- Después: volver a medir hacia el 2-ene-2027; ver una compactación automática en este chat y la primera `tg-*` a 400k.

## Documentación en Drive
- Agentes IA: entrada del 19-dic con 4 añadidos (arriba); agent-hz498: https://docs.google.com/document/d/1bTOruymQKUkge2nZ1WUw-1mAf6yYc1b2fRK2iVbyKa4/edit?tab=t.0#heading=h.9rr9nyjlm4ez. Todo como sugerencia. Falta: añadido con el Estado movido y la armonización, al cerrarlos.

## Aparcado
- Estructura C. `/doctor prompt-audit` tras armonizar. `sync.sh --trozos` lista como «sin subir» commits ya subidos (cuenta por hash): mejorarlo.
