# Tarea: formato de las respuestas en un estilo de salida y fuera del global
- Chat: «Formato de salida de respuestas · c25f91ba», https://claude.ai/code/session_01RiKWLjSNrSZu8Kb89H7uee, `claude --resume c25f91ba-3745-51bb-be29-3f32c150cf2a`
- Creado el 28-dic-2026, 01:0x. Último «Qué necesito de ti» usado: [5].
- Protocolo de Drive: no existe (Cerebro de Zerebro). Skills: `z4-apuntar-regla`, `z4-google-docs`, `z4-probar-scripts`.

## Objetivo
Que el formato de las respuestas se aplique siempre, se pueda pasar a cualquier IA (documento de Drive) y no alargue el CLAUDE.md global.

## Aprobado por Carlos
- 27-dic, «1. OK sí»: bloques con letra, números solo para las preguntas, opciones a, b, c.
- 27-dic, «1. OK» y «2. a. Sí, estio de salida»: documento propio y estilo de salida en vez de skill.
- 28-dic, ~01:00, «1. Sí, ok»: reparto en dos fases (fase 1, activar el estilo con la J entera en el global; fase 2, en unos días y avisándole antes, recortar la J).
- 28-dic, ~01:00, «2. Ok»: los pasos van como «Paso 1, Paso 2» en el global, el estilo y el documento.
- 29-dic, ~13:15: «1. OK» a subir y probar; «3. OK» a arreglar la huella de `sync.sh`.

## Hecho
- Estilo `~/.claude/output-styles/z4-formato.md`, activo por `"outputStyle": "z4-formato"` en `~/.claude/settings.json` (solo en chats nuevos). Deshacer: quitar esa línea.
- Global, J: dos frases de los pasos.
- [Formato de las respuestas de la IA - Z4](https://docs.google.com/document/d/19spPGdeJma_uBEXMSaXofR8HmJA3b3s8uDKGFBeLjeU/edit): «Paso 1, Paso 2» en dos viñetas (28-dic, edición directa). Se llega desde Índice General → Agentes IA.
- Agentes IA → «Historial general»: entrada del 28-dic (fase 1), como sugerencia.
- `sync.sh`, `z4_trozos.py`, `z4-cerebro-donde.py` y su prueba incluyen `output-styles/z4-*`. Todo subido el 29-dic (747b420), con OK de Carlos.

- Probado: chat nuevo de la app (Carlos, 29-dic) y `claude -p` con los ajustes de las `tg-*` (29-dic; 0,57 $): `z4-formato` activo, bloques con letra y preguntas numeradas. Sin mirar en una `tg-*` de verdad.
- `sync.sh` ya puede restaurar con `--si --huella` (33349d8; 41 BIEN, 0 MAL).
- Agentes IA → entrada del 29-dic, como sugerencia.

## Hallado el 29-dic, sin tocar
En `~/claude-config` hay 9 ficheros preparados sin commit con versiones antiguas (la mayoría, del 18 y 19-dic) y la rama local está muy separada de GitHub (118 commits propios, 771 por traer), porque `--trozos` sube sin mover la rama. Con eso, `sync.sh` completo se para antes de empezar. Comprobado: del global y de hechos, todas las líneas están en el fichero vivo o en el historial de GitHub; de pendientes, todas menos una, que está en el vivo con otra redacción o sitio (línea «Contenido pendiente del 588»). Los otros 6 son versiones que ya están en el historial.

## Siguiente paso
1. Mirar el formato en la primera `tg-*` nueva. 2. Con OK de Carlos, dejar limpio el clon (copia de `~/claude-config` antes; cotejar los commits locales con GitHub). 3. Fase 2, avisándole antes: `~/work/agent-hz498/20261227-formato-respuestas/reparte.py` y recortar la J con Edit; los chats abiertos, cerrados o reabiertos.

## Espera a Carlos ([5])
OK a limpiar el clon; fecha de la fase 2.
