# Tarea: nueva forma de trabajar (un chat por tarea, compactar en vez de relevo, cerebro ordenado)

Chat: «Forma de trabajar - relevos, formato y autonomía · 5f08a294», https://claude.ai/code/session_01RiKWLjNyU7mPHgVJt32eTh (`claude --resume 5f08a294-ec14-5688-a427-abd31a69fa05`). Actualizado: 19-dic-2026, 21:53. Fichero de tarea del piloto: se relee entero tras cada compactación. Último «Qué necesito de ti» usado: [10].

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
3. **Compactar antes de 1 h parado (condición de Carlos a la C): investigado (20:25).** No se puede lanzar `/compact` desde un hook ni desde un mensaje programado (doc oficial); la compactación en reposo existe en terminal (200k o más, ~1 h), pero en los chats de la app no se ha visto (0 de 163 con la 2.1.332). Hecho: el aviso de contexto nuevo (paquete de abajo) recuerda `/compact` antes de irse. Falta: medir con el script 5 si la 2.1.352 compacta en reposo; lo automático, solo con sesiones de terminal `--rc`, a decidir con datos. Detalle: pendientes (línea del 19-dic, 21:53) y Agentes IA.
4. **Reinicio del servidor de sesiones: HECHO (21:04) y comprobado (21:08).** Servidor 2.1.352 (pid 2975698); los chats vuelven al escribirles. Script `claude-config/agent-hz498/scripts/z4-claude-rc-reinicio` (`--seco` y `--real`; guarda y vuelta atrás en su cabecera). Cada reinicio crea un chat vacío: archivable. Detalle: Agentes IA, #heading=h.yfobjy51tq8x; registro en `~/.local/state/z4/claude-rc-reinicio-20261219-202728-real-2963327.log`.
5. **Vigía de versiones: HECHO y ACTIVADO (21:49, OK de Carlos al formato del 2.º chat).** `claude-config/agent-hz498/scripts/z4-claude-version-vigia` (+ `.service` y `.timer`, 11:37 y 19:37), instalado por copia en `~/.local/bin` y `~/.config/systemd/user` (si cambia el script, volver a copiarlo); próxima pasada 20-dic 11:37; apagar: `systemctl --user disable --now z4-claude-version-vigia.timer`. Abre «Claude Code <v> - novedades · <id>» (tmux `-L z4-version`, en un scope propio: sin él systemd mataba el chat al acabar la pasada; Opus 5.5 alto) con lo importante primero y recomendación; servidor viejo 3 días: chat corto; cierra sus procesos a los 3 días. Pruebas: 1.ª (aeab08f1) rechazada por Carlos; 2.ª «… · 36aa8681», https://claude.ai/code/session_01RiKWLn37x5GF484tF3u3Tt, aprobada. Su hallazgo (sin comprobar por mí): desde la 2.1.347 `/remote-control <nombre>` manda el nombre como mensaje y `z4-tarea` (línea 150) lo usa al reconectar; ese chat se lo pregunta a Carlos (apuntado en pendientes).
6. **Paquete de hooks para root: ESCRITO Y PROBADO sin root (21:53); falta que Carlos lo instale y la prueba real.** En `claude-config/agent-hz498/scripts/`: `z4-tarea-fichero.py` (nuevo; SessionStart `compact`: devuelve el `tarea-*.md` de `<cwd>/.claude` o `~/work/.claude` que lleve el id del chat en sus 2.000 primeros caracteres; Claude Code corta a 10.000 lo que añade un hook, así que entran 9.500 y, si mide más, manda leerlo con Read), `z4-aviso-contexto.py` (rehecho: sin estado; con 200k o más pide la última línea «Contexto: ~Nk. Si vas a tardar más de 1 h en volver, envía /compact antes de irte.»; calla si se acaba de compactar; sin «relevo») y `z4-instala-hooks-chat.sh` (copia congelada en `/usr/local/sbin/z4/hooks-chat-<fecha>/`, sumas, diff y pregunta; guarda el anterior; deshacer en su cabecera). Probado: 8 + 9 casos con entradas simuladas y el instalador en una maqueta con rutas cambiadas. Tras instalar, lo compruebo yo: `cmp` de lo congelado y lo instalado con el repo; chat de prueba en tmux con un fichero de tarea con palabra secreta, `/compact` y preguntarle la palabra; y que este chat recibe la línea del aviso.
- Hecho: (a) documentado en Agentes IA (abajo); (c) los 11 chats, archivados por Carlos (Claude no puede: «elevated_session_untrusted_device»; no reintentar); (d) purga de Cloudflare hecha por Carlos y comprobada (19:31), excepción en la regla H; (e) IAP: parche ya, en su chat (78975076, Opus 5.5; no archivar).

## Datos medidos (corregidos el 19-dic)
- 54 compactaciones en 14 días: 49 de `tg-*` (ventana 275k − 33k de búfer = 242k; en reposo a los 55 min con más de 200k) y 5 de chats abiertos en la app (2 a mano; 3 automáticas mientras corrían en terminal). Servidos por la app: 0 automáticas; 31 chats pasaron de 300k. Script: `5-compactaciones-por-tipo.py`.
- Arranque de un chat: 107k (CLAUDE.md 36,7k; herramientas 56,5k; skills 8,4k). Compactar, 0,9 $; relevo, 2,6 $; retomar tras 1 h, 1,06 $ de mediana.
- Los transcripts no se borran solos (`cleanupPeriodDays` 36500). `/tmp` es memoria: borradores de los chats viejos, en `~/work/borradores-chats-20261219/`.
- Chats archivados el 19-dic (ids locales): a85a7635, 15f2ddc9, eba9f5e8, 3200e085, 88b68170, 86f36f30, 99427924, 971cf3cd, 3ca24a92, 5135d32f y 9bed7f2c. Lo vivo de cada uno, en su bloque de pendientes; de Claude queda documentar `z4-hook-horas` (3200e085). Volver a uno: skill `z4-recuperar-chat`.

## Siguiente paso exacto
1. Cuando Carlos instale el paquete de hooks: comprobarlo (punto 6), documentarlo en Agentes IA y dejar este fichero por debajo de 9.500 caracteres.
2. Sugerencia en Cultura de empresa («Las dos, bien hechas»). Estado a `.claude/estado.md` y partir `pendientes.md`. Armonizar reglas (L, N, O, P con su «relevo a partir de los 275k» y «avísamelo al retomar», `z4-apuntar-regla`, que aún dice «espero el OK», y «Respaldo» de work) y reescribir `z4-relevo`. El global mide 64.497 caracteres (47.923 el 15-dic).
3. Lista de prioridades para Carlos: a qué chat empezar y con qué primer mensaje. Volver a medir a las dos semanas.

## Documentación en Drive (se revisa al cerrar cada paso; regla O del global)
- Escritas como sugerencia el 19-dic, 19:40 (comprobado por el subagente, que releyó los dos documentos): Agentes IA, «Nueva forma de trabajar con Claude: un chat por tarea, compactar en vez de relevo y ventana de 400k» (https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.ufgi6o98dfoz) y entrada corta en agent-hz498 con enlace (https://docs.google.com/document/d/1bTOruymQKUkge2nZ1WUw-1mAf6yYc1b2fRK2iVbyKa4/edit?tab=t.0#heading=h.9rr9nyjlm4ez). En Agentes IA hay 15 entradas sin aceptar.
- Añadidos en Agentes IA: reinicio (#heading=h.yfobjy51tq8x, 21:10) y Telegram a 400k + vigía (#heading=h.a3198wrtclxp, 21:42, sugerencia; comprobado por el subagente con el outline). Falta: hook y sugerencia en Cultura de empresa.

## Aparcado
- Estructura C. `/doctor prompt-audit` tras armonizar. `sync.sh --trozos` lista como «sin subir» commits ya subidos (cuenta por hash): mejorarlo.
