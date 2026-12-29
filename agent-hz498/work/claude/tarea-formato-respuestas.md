# Tarea: formato de las respuestas en un estilo de salida y fuera del global
- Chat: «Formato de salida de respuestas · c25f91ba», https://claude.ai/code/session_01RiKWLjSNrSZu8Kb89H7uee, `claude --resume c25f91ba-3745-51bb-be29-3f32c150cf2a`
- Creado el 28-dic-2026, 01:0x. Último «Qué necesito de ti» usado: [4].
- Protocolo de Drive: no existe (Cerebro de Zerebro). Skills: `z4-apuntar-regla`, `z4-google-docs`, `z4-probar-scripts`.

## Objetivo
Que el formato de las respuestas se aplique siempre, se pueda pasar a cualquier IA (documento de Drive) y no alargue el CLAUDE.md global.

## Aprobado por Carlos
- 27-dic, «1. OK sí»: bloques con letra, números solo para las preguntas, opciones a, b, c.
- 27-dic, «1. OK» y «2. a. Sí, estio de salida»: documento propio y estilo de salida en vez de skill.
- 28-dic, ~01:00, «1. Sí, ok»: reparto en dos fases (fase 1, activar el estilo con la J entera en el global; fase 2, en unos días y avisándole antes, recortar la J).
- 28-dic, ~01:00, «2. Ok»: los pasos van como «Paso 1, Paso 2» en el global, el estilo y el documento.

## Hecho
- Estilo `~/.claude/output-styles/z4-formato.md`, activo por `"outputStyle": "z4-formato"` en `~/.claude/settings.json` (solo en chats nuevos). Deshacer: quitar esa línea.
- Global, J: dos frases de los pasos.
- [Formato de las respuestas de la IA - Z4](https://docs.google.com/document/d/19spPGdeJma_uBEXMSaXofR8HmJA3b3s8uDKGFBeLjeU/edit): «Paso 1, Paso 2» en dos viñetas (28-dic, edición directa). Se llega desde Índice General → Agentes IA.
- Agentes IA → «Historial general»: entrada del 28-dic (fase 1), como sugerencia.
- `sync.sh`, `z4_trozos.py`, `z4-cerebro-donde.py` y su prueba incluyen `output-styles/z4-*`: commit local 7ff8247 (38 BIEN, 0 MAL).

## Bloqueado (28-dic, 01:05)
- El control del modo automático denegó por «Sensitive Information Leakage» una orden que hacía dos cosas: subir lo de abajo a GitHub y probar el estilo con `claude -p` y los ajustes de las `tg-*`. No se ejecutó ninguna. No dice cuál de las dos la causó. No repetir por otra vía: decide Carlos.
- Abrir un chat de prueba en la app: rechazado (`elevated_session_untrusted_device`); lo tiene que abrir Carlos.

## Sin subir
Trozos 90fe7bbe (global), 3e621fc6 (estilo), 4f93fa59 (settings.json), el commit 7ff8247 y los `.claude/*.md` de esta tarea. Volver a listar con `sync.sh --trozos` antes: los códigos cambian si cambia el trozo.

## Siguiente paso
1. Con el OK de Carlos, subir. 2. Con su prueba, dar por comprobado el estilo en un chat de la app; en una `tg-*`, mirar la primera que se abra. 3. Fase 2, avisándole antes: `~/work/agent-hz498/20261227-formato-respuestas/reparte.py` (rehace el reparto y comprueba que no se pierde ninguna línea) y recortar la J con Edit; los chats abiertos tienen que estar cerrados o reabiertos.

## Espera a Carlos ([4])
OK a la subida y a la prueba; mensaje de prueba en un chat nuevo; arreglo de la huella de `sync.sh` (el `diff` de `a_local` lleva la ruta temporal en la cabecera, la huella cambia en cada ejecución y restaurar con `--si --huella` da siempre «ALTO»; arreglo: `diff -uN --label`).
