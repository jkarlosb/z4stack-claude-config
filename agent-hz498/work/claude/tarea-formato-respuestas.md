# Tarea: formato de las respuestas en un estilo de salida y fuera del global
- Chat: «Formato de salida de respuestas · c25f91ba», https://claude.ai/code/session_01RiKWLjSNrSZu8Kb89H7uee, `claude --resume c25f91ba-3745-51bb-be29-3f32c150cf2a`
- Creado el 28-dic-2026, 01:0x. Último «Qué necesito de ti» usado: [11].
- Protocolo de Drive: no existe (Cerebro de Zerebro). Skills: `z4-apuntar-regla`, `z4-google-docs`, `z4-probar-scripts`.

## Objetivo
Que el formato de las respuestas se aplique siempre, se pueda pasar a cualquier IA (documento de Drive) y no alargue el CLAUDE.md global.

## Aprobado por Carlos
- 27-dic, «1. OK sí»: bloques con letra, números solo para las preguntas, opciones a, b, c.
- 27-dic, «1. OK» y «2. a. Sí, estio de salida»: documento propio y estilo de salida en vez de skill.
- 28-dic, ~01:00, «1. Sí, ok»: reparto en dos fases (fase 1, activar el estilo con la J entera en el global; fase 2, en unos días y avisándole antes, recortar la J).
- 28-dic, ~01:00, «2. Ok»: los pasos van como «Paso 1, Paso 2» en el global, el estilo y el documento.
- 29-dic, ~13:15: «1. OK» a subir y probar; «3. OK» a arreglar la huella de `sync.sh`.
- 29-dic, ~13:40 ([5]): «1. OK» a dejar la copia local igual que GitHub; «2. Hazlo ya y avisa a los chats abiertos, y hazlo asi siempre, tenemos que avanzar» (fase 2).

## Hecho
- Estilo `~/.claude/output-styles/z4-formato.md`, activo por `"outputStyle": "z4-formato"` en `~/.claude/settings.json` (solo en chats nuevos). Deshacer: quitar esa línea.
- Global, J: dos frases de los pasos.
- [Formato de las respuestas de la IA - Z4](https://docs.google.com/document/d/19spPGdeJma_uBEXMSaXofR8HmJA3b3s8uDKGFBeLjeU/edit): «Paso 1, Paso 2» en dos viñetas (28-dic, edición directa). Se llega desde Índice General → Agentes IA.
- Agentes IA → «Historial general»: entrada del 28-dic (fase 1), como sugerencia.
- `sync.sh`, `z4_trozos.py`, `z4-cerebro-donde.py` y su prueba incluyen `output-styles/z4-*`. Todo subido el 29-dic (747b420), con OK de Carlos.

- Probado: chat nuevo de la app (Carlos, 29-dic) y `claude -p` con los ajustes de las `tg-*` (29-dic; 0,57 $): `z4-formato` activo, bloques con letra y preguntas numeradas. Sin mirar en una `tg-*` de verdad.
- `sync.sh` ya puede restaurar con `--si --huella` (33349d8; 41 BIEN, 0 MAL).
- Agentes IA → entrada del 29-dic, como sugerencia.

- **Fase 2 hecha (29-dic, 13:46):** J del global recortada (79.783 → 74.610 caracteres, 271 → 259 líneas; ninguna línea perdida, `reparte.py`). Deshacer: `agent-hz498/20261227-formato-respuestas/global-antes-20261229.md` (solo la J).
- Avisados los 7 chats abiertos sin estilo o en duda; 6 lo tienen apuntado en su fichero de tarea. Las dos `tg-*` abiertas ya tenían el estilo.
- **Corrección:** dije que un chat ya abierto no coge el estilo. No es siempre así: `c25f91ba` y `2e095d6f` lo tienen desde el 28-dic, a la 01:0x; `b7894b34` y `92aa80b5` compactaron después y siguen sin él. No sé de qué depende.
- **Copia local de `claude-config` igual que GitHub (29-dic, 13:43)** y causa arreglada: `errores.md`, 29-dic, «aviso visto y no contado».

- 29-dic, ~13:55 ([6]): «1. OK» a subirlo todo, «2. OK» a la regla (ya en `z4-apuntar-regla`, punto 5) y «3. OK» a borrar la copia el 5-ene.
- Formato visto en dos `tg-*` de verdad (`d6d1f47c` y `784fbc63`, 29-dic): bloques con letra y preguntas numeradas.

## Cerrada (29-dic-2026)
Todo subido a GitHub el 29-dic, 17:55 (cea7793; «3. sí» de Carlos, [10]). Permiso fijo de `sync.sh`, puesto con OK de Carlos ([11]); control de secretos en `sync.sh`, «No hace falta». Partir `pendientes.md` va en el chat «Gestor de tareas pendientes · 322057bf». El 5-ene-2027, a las 10:23, un temporizador de agent-hz498 borra solo `agent-hz498/20261229-claude-config-copia/`, si el repo está sano. Anular: `systemctl --user disable --now z4-borra-copia-claude-config-20270105.timer`.
