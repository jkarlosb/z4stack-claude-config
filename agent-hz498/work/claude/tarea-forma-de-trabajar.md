# Tarea: nueva forma de trabajar (un chat por tarea, compactar en vez de relevo, cerebro ordenado)

Chat: «Forma de trabajar - relevos, formato y autonomía · 5f08a294», https://claude.ai/code/session_01RiKWLjNyU7mPHgVJt32eTh (`claude --resume 5f08a294-ec14-5688-a427-abd31a69fa05`). Actualizado: 19-dic-2026, 19:37. Fichero de tarea del piloto: se relee entero tras cada compactación. Último «Qué necesito de ti» usado: [3]; la respuesta en curso usa [4].

## Objetivo
Que Carlos trabaje con un chat por tarea, sin perder el objetivo ni información, con menos preguntas de organización y con un cerebro (CLAUDE.md, skills, pendientes) más corto y sin contradicciones.

## Alcance
- Dentro: reglas de formato y autonomía; ficheros de tarea y hook que los devuelve tras compactar; ventana de compactación de todos los chats; versión de Claude Code y avisos de versión; aviso de contexto; sacar el Estado del CLAUDE.md de work; partir `pendientes.md`; cerrar los chats viejos; armonizar reglas sustituidas; estructura A.
- Fuera: el trabajo de fondo de cada chat cerrado (en pendientes) y la limpieza grande del global (29-dic).

## Aprobado por Carlos (19-dic-2026)
- Respuestas por bloques (global, J). En organización, GitHub y documentación: hacer y contarlo; nunca perder información ni pisar lo de otros; OK antes de eliminar (global, D).
- Piloto «una tarea = un chat = un fichero de tarea». Relevo solo al cambiar de tarea o si el chat se tuerce.
- Contradicciones: preguntar y arreglar (C). Bien antes que rápido (D). Filosofía «Las dos, bien hechas» (global).
- Estructura A (global = cómo trabaja Claude; work = solo agent-hz498, sin Estado). C, si acaso, tras el piloto.
- Este chat sigue en Fable 5.2 por decisión suya: no proponerle bajar de modelo.
- Ventana de 400k para todo: chats de la app y tareas de Telegram. Zentralita (150k) no se ha tocado ni se ha pedido: decírselo.
- «Hazlo bien, no rápido: plan antes de tocar nada que necesite root o reinicio, y prueba cada cosa antes de darla por hecha.»

## Encargo de las 19:2x: estado de cada punto
1. **Chats de la app a 400k: hecho y probado (19:32).** `"autoCompactWindow": 400000` en `~/.claude/settings.json` (copia del anterior en el scratchpad). Misma orden antes y después (`<binario> -p "/context"`, entorno limpio, carpeta de prueba): la 2.1.332 pasó de «43k / 1m» a «45,2k / 400k»; la 2.1.352 ya daba «/ 400k». Falta la prueba en vivo: que un chat servido por la app se compacte solo hacia 367k (este iba por 364k a las 19:36). Deshacer: quitar la línea.
2. **Telegram a 400k: plan, sin hacer.** `VENTANA=400000` en `claude-config/agent-hz498/telegram/z4-tarea` (líneas 26 y 38) y README; commit; Carlos instala con `sudo z4-tg-instalar <commit>` siguiendo la skill `z4-zentralita` (antes, lo que Zentralita tenga sin subir; se instala el último commit que toca `telegram/`). Las `tg-*` abiertas siguen a 275k hasta reabrirse. Probar: `z4-tarea` nueva y mirar `/context` o esperar su primera compactación a unos 367k. Textos con «275k»: Compact instructions de work, global P, skill `z4-recuperar-chat`.
3. **Compactación en reposo en la app: investigado.** No existe en los chats que sirve `claude remote-control` (doc: solo terminal interactiva, panel de VS Code y Desktop en local o por SSH; medido: 163 chats, 0). Lo que ahorraría: 101 retomadas tras 55 min o más costaron 111 $ en 14 días; 44 tenían más de 200k (66 $); ahorro estimado 15 $ (1 %), y a cambio una compactación más en cada pausa (94 chats terminaron con más de 200k). Opciones: A) abrir los chats como sesiones de terminal con `--rc` (como las `tg-*`), con un lanzador en vez del botón de la app; B) Desktop por SSH desde el Mac; C) no perseguirlo. Recomendación: C. Decide Carlos.
4. **Reinicio del servidor de sesiones: plan, sin hacer.** Unidad de usuario `claude-rc.service` (tmux `-L claude-rc`, sesión `rc`; `Restart=always`). `systemctl --user restart claude-rc.service` como agent, sin root. Doc oficial: al parar el servidor sus chats dejan de responder; al arrancarlo en la misma carpeta vuelven (hasta unas 4 h después; pasado eso, `claude --resume <id> --rc`). Corta el turno que esté en marcha, también el de este chat: se hace con todos los chats parados; lo lanza Carlos con una orden o un temporizador que yo deje. Antes: chats archivados y fichero de tarea al día. Después: comprobar versión de los hijos y que este chat responde.
5. **Aviso de versión: diseño, sin hacer.** Script `z4-claude-version-vigia` con temporizador de usuario (sin root, sin IA): compara la versión instalada (`readlink -f ~/.local/bin/claude`) con la del servidor (`/proc/<pid>/exe`) y con la última avisada. Si hay versión nueva: abre un chat nuevo (tmux + `claude --rc --model claude-opus-5-5` con un encargo autónomo: leer el changelog oficial entre las dos versiones, qué nos afecta, recomendaciones de Anthropic, y proponer el reinicio). Cubre también el encargo (b).
- (a) Documentar en Agentes IA: **hecho** (enlaces en «Documentación en Drive», abajo). Los pasos siguientes van como añadido.
- (c) Archivar los 11: **Claude no puede** (error literal: «elevated_session_untrusted_device… only accepts requests made from one of its owner's trusted devices»; no reintentar). Los archiva Carlos. No archivar este ni «IAP parches…» (78975076). Después: ayudarle con prioridades, a qué chat empezar y con qué primer mensaje.
- (d) Purga: **hecha por Carlos y comprobada (19:31)**: origen 403 y, por Cloudflare, 403 con `BYPASS` en las 2 URL. somoslievre.com está en la cuenta de tech@. Excepción escrita en la regla H; Estado y pendientes actualizados.
- (e) IAP: parche ya; chat nuevo de Carlos en Opus 5.5.
- Novedades 2.1.333-2.1.352 (CHANGELOG de GitHub, leído por un subagente el 19-dic; citas cortadas a 125 caracteres): nada que nos rompa, visto lo que usamos (sin `CLAUDE_CONFIG_DIR`, sin sandbox); las `tg-*` ya corren la 2.1.352 desde el 18-dic con los mismos hooks, skills y SSH. A favor del reinicio: «auto» a 400k (2.1.334); `claude remote-control` ya no reabre sesiones archivadas al arrancar (2.1.348); una sesión retomada ya no repite una orden cortada a medias (2.1.349); los transcripts ya no crecen gigas con cada compactación ni se pierde conversación al retomar en sesiones SDK (2.1.352); tras compactar ya no se le dice a Claude que siga sin preguntar (2.1.347). Cambia: tras compactar ya no se readjuntan ficheros subidos, descargas ni resultados guardados (2.1.333): más motivo para el hook del fichero de tarea. No hay página de recomendaciones por versión: el vigía leerá ese CHANGELOG.

## Datos medidos (corregidos el 19-dic)
- 54 compactaciones en 14 días: 49 de `tg-*` (ventana 275k − 33k de búfer = 242k; en reposo a los 55 min con más de 200k) y 5 de chats abiertos en la app (2 a mano; 3 automáticas mientras corrían en terminal). Servidos por la app: 0 automáticas; 31 chats pasaron de 300k. Script: `5-compactaciones-por-tipo.py`.
- La app la sirve `claude remote-control` (pid 229836, desde el 9-dic) con la 2.1.332; antes de la 2.1.334 «Automático» = 1M. En disco, 2.1.352.
- Arranque de un chat: 107k (CLAUDE.md 36,7k; herramientas 56,5k; skills 8,4k). Compactar, 0,9 $; relevo, 2,6 $; retomar tras 1 h, 1,06 $ de mediana.
- Coste por llamada estimado: 275k, 0,054 $; 300k, 0,053 $; 400k, 0,057 $; 500k, 0,064 $.
- `z4-aviso-contexto`: solo avisa; instalado a 200k y dice «relevo»; tras un `/compact` da la cifra vieja.
- Los transcripts no se borran solos (`cleanupPeriodDays` 36500). `/tmp` es memoria: borradores de los chats viejos copiados en `~/work/borradores-chats-20261219/`.

## Los 11 chats por archivar (todo apuntado en pendientes, cotejado dos veces)
a85a7635 Autorizar Claude por Telegram (hook de encargos duplicados; 7 decisiones de la revisión A) · 15f2ddc9 ID de chat en título · eba9f5e8 Limpieza de copias en Drive (Equipate77; documentar paso 10 de B) · 3200e085 Z4 Servers nombres (documentar `z4-hook-horas`, tarea de Claude) · 88b68170 Niveles de acceso (`agent-diag` en PR) · 86f36f30 Script aviso contexto · 99427924 diazaparicio (droplet e IP) · 971cf3cd Solid (regla de tech@; IAP ya en su chat) · 3ca24a92 tg-anka colgada · 5135d32f Migración de IAP (A.4 y A.5) · 9bed7f2c lista de pendientes. Volver a uno: skill `z4-recuperar-chat`.

## Siguiente paso exacto
1. Enviar la respuesta [4] con: lo hecho y probado, los planes 2, 4 y 5, las opciones del 3 y la lista de chats que archiva él.
2. Con sus respuestas: commit de `z4-tarea` a 400k e instalación; reinicio; vigía de versiones; paquete del hook `SessionStart` (`compact`) y aviso de contexto nuevo.
3. Sugerencia en Cultura de empresa («Las dos, bien hechas»). Estado a `.claude/estado.md` y partir `pendientes.md` (con los chats archivados). Armonizar reglas y reescribir `z4-relevo`.
4. Lista de prioridades con el primer mensaje de cada chat. Volver a medir a las dos semanas.

## Documentación en Drive (se revisa al cerrar cada paso; regla O del global)
- 19-dic: no se estaba documentando en Drive (lo preguntó Carlos). **Escritas como sugerencia (19-dic, 19:40; comprobado a las 19:41 por el informe del subagente, que releyó los dos documentos; yo no los he vuelto a leer):** Agentes IA, entrada «Nueva forma de trabajar con Claude: un chat por tarea, compactar en vez de relevo y ventana de 400k» (https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.ufgi6o98dfoz) y entrada corta en agent-hz498 con enlace a ella (https://docs.google.com/document/d/1bTOruymQKUkge2nZ1WUw-1mAf6yYc1b2fRK2iVbyKa4/edit?tab=t.0#heading=h.9rr9nyjlm4ez). En Agentes IA hay 15 entradas sin aceptar.
- Falta: sugerencia en Cultura de empresa («Las dos, bien hechas»); añadido a Agentes IA con cada paso que se cierre (Telegram a 400k, reinicio, vigía de versiones, hook).
- Hallazgo del 19-dic, 19:37: este chat, abierto antes del cambio, pasó de 367k (376k) sin compactarse: los chats ya abiertos no cogen el ajuste; sí los nuevos (prueba sin pantalla). Ojo para el reinicio: `ExecStop` de `claude-rc.service` hace `tmux -L claude-rc kill-server`, que mata también las `tg-*` abiertas en ese tmux; reiniciar solo con ese tmux sin tareas, o matando solo la sesión `rc`.

## Aparcado
- Estructura C. `/doctor prompt-audit` tras armonizar. `sync.sh --trozos` lista como «sin subir» commits ya subidos (cuenta por hash, no por contenido): mejorarlo.
