# Tarea: nueva forma de trabajar (un chat por tarea, compactar en vez de relevo, cerebro ordenado)

Chat: «Forma de trabajar - relevos, formato y autonomía · 5f08a294», https://claude.ai/code/session_01RiKWLjNyU7mPHgVJt32eTh (`claude --resume 5f08a294-ec14-5688-a427-abd31a69fa05`). Actualizado: 19-dic-2026, 19:06. Es el fichero de tarea del piloto: se relee entero después de cada compactación. Último «Qué necesito de ti» usado: [3].

## Objetivo
Que Carlos trabaje con un chat por tarea, sin perder el objetivo ni información, con menos preguntas de organización y con un cerebro (CLAUDE.md, skills, pendientes) más corto y sin contradicciones.

## Alcance
- Dentro: reglas de formato y de autonomía; ficheros de tarea y hook que los vuelve a meter tras compactar; ventana de compactación de los chats de la app; texto y umbral del aviso de contexto; sacar el Estado del CLAUDE.md de work; partir `pendientes.md` por frentes; cerrar los chats abiertos sin perder nada; armonizar las reglas que quedaron sustituidas; estructura de los CLAUDE.md.
- Fuera: el trabajo de fondo de cada chat que se cierra (sigue en pendientes) y la limpieza grande del global (29-dic).

## Aprobado por Carlos (19-dic-2026)
- Respuestas por bloques y cierre como índice (global, J).
- En organización, GitHub y documentación: hacer y contarlo, sin pedir OK. Nunca perder información ni historial ni pisar lo de otros; OK antes de eliminar (global, D).
- OK al piloto «una tarea = un chat = un fichero de tarea».
- Relevo solo al cambiar de tarea, o si el chat se ha torcido. Sin tope por número de compactaciones.
- Cerrar ya todos los chats abiertos, bien hecho. OK a que los archive Claude, pero preguntó si es 100 % seguro volver a ellos: contestado el 19-dic por la tarde; falta su «adelante».
- Contradicción entre instrucciones: preguntar y arreglar, no elegir (global, C).
- Hacerlo bien va antes que hacerlo rápido (global, D). MVP y largo plazo, «ambas bien hechas, con cuidado, pies de plomo, asegurarse, no dar por hecho, seguir protocolos» (global, Filosofía, viñeta «Las dos, bien hechas»).
- Estructura del cerebro: **A** (dos niveles limpios: global = cómo trabaja Claude en Z4; `work/CLAUDE.md` = solo agent-hz498, sin Estado). C (partir el global por temas), solo tras el piloto y si siguen los choques entre chats: «ya pensaremos mejor en ese caso».
- Este chat sigue en Fable 5.2 por decisión de Carlos («máximo esfuerzo y fiabilidad para estas decisiones»): no volver a proponerle bajar de modelo aquí.
- Lo heredado de los chats que se cierran, después de terminar esto, salvo lo que Claude recomiende hacer antes.

## Hecho
- 15:20: reglas J y D en el global (d52c41f); analítica en `claude-config/agent-hz498/20261219-analitica-sesiones/` (e1f0743).
- 17:0x: subido a GitHub todo lo que los chats abiertos tenían sin subir (af8b51b). 17:04: reglas C y D en el global; este fichero (ec22153).
- 18:43: Carlos compactó este chat con `/compact` (de 503k a 145k en la primera llamada siguiente); el fichero volvió al contexto.
- 18:5x-19:06: segunda pasada a los 11 chats; borradores de sus carpetas temporales copiados a `~/work/borradores-chats-20261219/`; viñeta de la Filosofía en el global; corregido el dato de la compactación (abajo); script `5-compactaciones-por-tipo.py` en la carpeta de analítica.

## Datos medidos que deciden (corregidos el 19-dic, 19:06)
- **Error corregido:** las compactaciones «a unos 245k» no eran de los chats de la app. De 54 en 14 días, 49 son de tareas `tg-*` (ventana de 275k menos 33k de búfer = 242k; en reposo, a los 55 min si pasan de 200k) y 5 de chats abiertos en la app: 2 a mano de Carlos (372k y 427k) y 3 automáticas, las tres mientras el chat corría recuperado en terminal.
- **Los chats de la app, hoy, no se compactan solos.** Los sirve `claude remote-control` (pid 229836, arrancado el 9-dic) con Claude Code 2.1.332; el binario en disco ya es 2.1.352. Antes de la 2.1.334, «Automático» es la ventana entera de 1M: compactaría a unos 967k (captura de Carlos: 337,3k usados + 33k de búfer + 629,7k libres = 1M). La compactación en reposo solo vale en sesiones de terminal. Medido: 30 chats de la app pasaron de 300k y ninguno se compactó solo; el mayor, este, 491k.
- Desde la 2.1.334, «Automático» es 400k (compacta a unos 367k) en los modelos de 1M. Se fija con `/autocompact <n>` (se guarda por modelo) o con `autoCompactWindow` en `~/.claude/settings.json` (todos los modelos); `CLAUDE_CODE_AUTO_COMPACT_WINDOW` manda sobre todo (así van las `tg-*`). Fuente: code.claude.com/docs/en/model-config (leída en parte resumida, no literal).
- Arranque de un chat (captura): 107k = CLAUDE.md 36,7k + herramientas del sistema 28,9k + herramientas MCP 27,6k + skills 8,4k + resto 5,9k.
- Compactar cuesta unos 0,9 $ y un relevo 2,6 $ de mediana. Retomar un chat parado más de 1 h recarga todo el contexto: 1,06 $ de mediana; 337k en Opus, unos 2,7 $.
- Coste estimado por llamada con la compactación repartida (margen del 20 %): ventana de 275k, 0,054 $; 300k, 0,053 $; 400k, 0,057 $; 500k, 0,064 $. Con 400k, la mitad de compactaciones que con 275k.
- `z4-aviso-contexto` solo avisa. El instalado salta a 200k y recomienda relevo. Fallo visto: justo después de un `/compact` da la cifra de antes (491k).
- `cleanupPeriodDays` = 36500: los transcripts no se borran solos. `/tmp` es memoria (tmpfs): las carpetas temporales de los chats se pierden al reiniciar.

## Chats sin archivar el 19-dic (11) y lo que dejan vivo
Cotejados dos veces (última petición y última lista de «Qué necesito de ti» de cada uno, frente a pendientes). Todo está apuntado y subido.
1. «Autorizar Claude por Telegram con seguridad · a85a7635»: instalar el hook de encargos duplicados (orden con sudo, en pendientes) y lista de 7 decisiones de la «revisión A» (pendientes → «Autorizar a Claude por Telegram con seguridad» → «19-dic, 04:03-04:19»).
2. «ID de chat en título de sesiones · 15f2ddc9»: nada (este chat lleva el id).
3. «Limpieza y rotación de copias en Drive» (eba9f5e8): URGENTE, purgar en Cloudflare las 2 URL de la copia de la BD de somoslievre; sugerencias del Historial web de Equipate77 y su entrada; documentar el paso 10 de B (z4stack y WEB - Z4 STUDIOS). Borradores: `borradores-chats-20261219/eba9f5e8/doc/`.
4. «Z4 Servers propuesta de nombres» (3200e085): documentar `z4-hook-horas` (tarea de Claude, OK ya dado).
5. «Niveles de acceso y diagnóstico Claude» (88b68170): alta de `agent-diag` en PR con Carlos delante.
6. «Script z4 aviso contexto · 86f36f30»: nada.
7. «diazaparicio estático - Fase 0» (99427924): Carlos crea el droplet y pasa la IP; certificado root corto de staging-hz499.
8. «Alertas seguridad Solid y parches» (971cf3cd): regla de tech@ y correo de prueba; **IAP: ¿parche ya en Dinahosting o esperar a la migración?** (fallos explotables sin login desde, al menos, el 11-dic; la primera pasada no se lo contó a Carlos).
9. «Sesión tg-anka-baja-hosting colgada» (3ca24a92): nada.
10. «Migración de IAP a iap-hz512» (5135d32f): la instalación del aviso la sustituye la del piloto. A.4 y A.5 siguen en pendientes.
11. «necesito una lista de pendientes organizada…» (9bed7f2c): nada.

Volver a uno, archivado o no: skill `z4-recuperar-chat` (tmux + `claude --resume <id> --rc`). Recarga todo su contexto y trae en él las reglas y la estructura de cuando se paró.

## Siguiente paso exacto
1. Carlos decide la ventana de compactación de los chats de la app (recomendado: 400k fija en `~/.claude/settings.json`) y da el «adelante» para archivar.
2. Paquete de instalación único (root; copia congelada): hook `SessionStart` con origen `compact` que imprime el fichero de tarea del chat, y `z4-aviso-contexto` nuevo (avisa de actualizar el fichero de tarea antes de la compactación, umbral ligado a la ventana, sin cifra vieja tras compactar, sin «relevo»). Se prueba compactando un chat de prueba.
3. Sugerencia en Cultura de empresa → Cómo decidimos con «Las dos, bien hechas» (skill `z4-google-docs`).
4. Con los chats cerrados: el Estado del CLAUDE.md de work pasa a `.claude/estado.md` y `pendientes.md` se parte por frentes (mover sin borrar, cuadrando recuentos; adaptar `sync.sh`). Con eso queda la estructura A.
5. Armonizar las reglas sustituidas (L, N, O, P, skills `z4-relevo` y `z4-apuntar-regla`, «Respaldo» de work) y reescribir `z4-relevo`.
6. Volver a medir a las dos semanas con los scripts de analítica.

## Esperando a Carlos
- Ventana de compactación: ¿400k fija? «Adelante» para archivar los 11 chats.
- Antes de seguir con lo demás: purga de Cloudflare (2 URL) y decidir lo de IAP.

## Aparcado
- Estructura C (reglas por tema en `~/.claude/rules/`): tras el piloto, si siguen los choques.
- Ventana de las `tg-*`: con 275k quedan unos 127k de trabajo entre compactaciones (49 en 14 días). Revisar tras el piloto.
- Reiniciar `claude remote-control` para que la app use la versión nueva: no hace falta si se fija la ventana; como mucho, con la mudanza a agent-hz511.
- `/doctor prompt-audit`: después de armonizar.
