# Tarea: nueva forma de trabajar (un chat por tarea, compactar en vez de relevo, cerebro ordenado)

Chat: «Forma de trabajar - relevos, formato y autonomía · 5f08a294», https://claude.ai/code/session_01RiKWLjNyU7mPHgVJt32eTh (`claude --resume 5f08a294-ec14-5688-a427-abd31a69fa05`). Actualizado: 19-dic-2026, 20:25. Fichero de tarea del piloto: se relee entero tras cada compactación. Último «Qué necesito de ti» usado: [5]; la siguiente es [6].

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
- Este chat sigue en Fable 5.2 por decisión suya: no proponerle bajar de modelo.
- Ventana de 400k para todo: chats de la app y tareas de Telegram. Zentralita (150k) no se ha tocado ni se ha pedido: decírselo.
- «Hazlo bien, no rápido: plan antes de tocar nada que necesite root o reinicio, y prueba cada cosa antes de darla por hecha.»
- qn4 (20:04 dentro de un `/compact`; reenviado 20:09): compactación en reposo = C, «pero nos aseguramos que los autocompacts sean antes de estar 1h sin estar delante… mira si eso se puede»; reinicio: «OK, hazlo… hazlo ya»; los 11 chats, archivados por él.

## Encargo de las 19:2x: estado de cada punto
1. **Chats de la app a 400k: hecho y probado (19:32).** `"autoCompactWindow": 400000` en `~/.claude/settings.json` (deshacer: quitar la línea). No lo cogen los chats ya abiertos. Falta verlo en vivo: un chat de la app compactándose solo hacia 367k.
2. **Telegram a 400k: plan, sin hacer.** `VENTANA=400000` en `claude-config/agent-hz498/telegram/z4-tarea` (líneas 26 y 38) y README; commit; Carlos instala con `sudo z4-tg-instalar <commit>` siguiendo la skill `z4-zentralita` (antes, lo que Zentralita tenga sin subir; se instala el último commit que toca `telegram/`). Las `tg-*` abiertas siguen a 275k hasta reabrirse. Probar con una nueva. Textos con «275k»: Compact instructions de work, global P, skill `z4-recuperar-chat`, `telegram/README.md`.
3. **Compactar antes de 1 h parado (condición de Carlos a la C): investigado (20:25).** Doc oficial (subagente, 19-dic): no hay forma documentada de lanzar `/compact` desde un hook, un mensaje programado ni un prompt de SDK (la página de costes dice hacerlo a mano antes de irse); la compactación en reposo existe con 200k o más (`CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`, suelo 100k), cerca de 1 h parado y caché de 1 h, pero la doc no dice si vale en chats servidos por `claude remote-control`; medido con la 2.1.332: 0 de 163. Propuesta: (i) aviso de contexto nuevo: con 200k o más, la última línea de la respuesta le recuerda «si vas a tardar más de 1 h, `/compact` antes de irte»; (ii) medir con el script 5, unos días después del reinicio, si la 2.1.352 compacta en reposo los chats servidos; (iii) automático de verdad, solo con la opción A (sesiones de terminal `--rc`), a decidir con esos datos.
4. **Reinicio del servidor de sesiones: preparado y probado; se arma al final del turno de las 20:1x-20:2x (la hora exacta, en el registro).** Script `claude-config/agent-hz498/scripts/z4-claude-rc-reinicio` (`--seco` y `--real`; guarda: solo `rc` en el tmux `claude-rc`, ningún chat con turno en marcha ni procesos, calma y versión distinta; parada con Ctrl+C y `systemctl --user restart claude-rc.service`; vuelta atrás en su cabecera). Probado: seco con los 2 chats reales (dice NO mientras trabajan), guarda y reinicio entero contra una maqueta, y arranque de `claude remote-control` 2.1.352 en una carpeta de prueba («Ready», sin preguntas; sale con un Ctrl+C). Lanzado con `systemd-run --user` (unidad `z4-claude-rc-reinicio-<hora>`), `--calma 300 --espera 180`: salta cuando este chat y el de IAP (78975076) lleven 5 min parados. Registro: `~/.local/state/z4/claude-rc-reinicio-*-real-*.log`. Doc: `claude remote-control` en la misma carpeta «brings back every session the server was serving» (unas 4 h de margen); creará además un chat vacío nuevo. **Al volver (Carlos escribe aquí): leer el registro; comprobar versión del servidor y de los hijos (`readlink /proc/<pid>/exe`), que este chat y el de IAP responden, modelo de cada uno y `/context` «/ 400k»; documentarlo.** Si este chat no responde: chat nuevo, «recupera el chat 5f08a294».
5. **Aviso de versión: diseño, sin hacer.** Script `z4-claude-version-vigia` con temporizador de usuario (sin root, sin IA): compara la versión instalada (`readlink -f ~/.local/bin/claude`) con la del servidor (`/proc/<pid>/exe`) y con la última avisada. Con versión nueva abre un chat (tmux + `claude --rc --model claude-opus-5-5`) con un encargo autónomo: leer el CHANGELOG oficial (GitHub, `anthropics/claude-code`) entre las dos versiones, qué nos afecta, y proponer el reinicio (con `z4-claude-rc-reinicio`). No activar el temporizador sin enseñarle la prueba.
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
1. Comprobar el reinicio (punto 4) y documentarlo: añadido a Agentes IA (reinicio, script, novedades de la versión, respuesta sobre compactar antes de 1 h).
2. `z4-tarea` a 400k (punto 2). Vigía de versiones en seco (punto 5).
3. Paquete único para root: hook `SessionStart` (`compact`) que devuelve el fichero de tarea del chat, y `z4-aviso-contexto` nuevo (umbral ligado a la ventana, sin cifra vieja tras compactar, sin «relevo», recordatorio de `/compact` antes de una pausa larga).
4. Sugerencia en Cultura de empresa («Las dos, bien hechas»). Estado a `.claude/estado.md` y partir `pendientes.md`. Armonizar reglas y reescribir `z4-relevo`.
5. Lista de prioridades para Carlos: a qué chat empezar y con qué primer mensaje. Volver a medir a las dos semanas.

## Documentación en Drive (se revisa al cerrar cada paso; regla O del global)
- Escritas como sugerencia el 19-dic, 19:40 (comprobado por el subagente, que releyó los dos documentos): Agentes IA, «Nueva forma de trabajar con Claude: un chat por tarea, compactar en vez de relevo y ventana de 400k» (https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.ufgi6o98dfoz) y entrada corta en agent-hz498 con enlace (https://docs.google.com/document/d/1bTOruymQKUkge2nZ1WUw-1mAf6yYc1b2fRK2iVbyKa4/edit?tab=t.0#heading=h.9rr9nyjlm4ez). En Agentes IA hay 15 entradas sin aceptar.
- Falta: añadido a Agentes IA con cada paso que se cierre (reinicio, Telegram a 400k, vigía, hook) y sugerencia en Cultura de empresa.

## Aparcado
- Estructura C. `/doctor prompt-audit` tras armonizar. `sync.sh --trozos` lista como «sin subir» commits ya subidos (cuenta por hash): mejorarlo. Carpeta vacía `~/work/.prueba-rc-20261219` (prueba de arranque): la borra Carlos o con su OK.
