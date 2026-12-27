# Tarea: MCP y «code mode», y mejoras para Zerebro, Zentralita, Zecretario y Zeguridad
- Chat: «Agentes IA y MCP - ¿murió MCP? y mejoras para Zerebro, Zentralita, Zecretario y Zeguridad · e828ce2b», https://claude.ai/code/session_01RiKWLnvMvsSk4TvjUw8KEG, `claude --resume e828ce2b-b668-573a-8e64-a6d9df14f8ec`
- Creado el 27-dic-2026, 21:00 (tras una compactación). Último «Qué necesito de ti» usado: [9].
- Protocolo de Drive: no existe (investigación). Skills: `z4-error`, `z4-probar-scripts`, `z4-google-docs`.

## Objetivo
Explicar a Carlos el vídeo «MCP ya murió o no?» y el estado actual del tema, decir si necesitamos MCP y qué mejorar. **Hecho y documentado (27-dic).** Las mejoras, con orden y cada una en su chat.

## Aprobado por Carlos
- 27-dic: que me acuerde SIEMPRE de pedir la transcripción cuando dé un vídeo → `z4-hook-video`, instalado y comprobado. Descartado `z4-hook-bot`.
- 27-dic: documentar mi opinión («Scripts antes que instrucciones» es «code mode» hecho a mano) → entrada en Agentes IA.
- 27-dic, «1. OK, a»: control A, mirar nuestros apuntes antes de recomendar → `z4-hook-mapa`, instalado por él.
- 27-dic, 21:27, «1. OK, me vale el orden»: Google Docs, pruebas, recorte del global y seguridad de agentes.

## Hecho
- Agentes IA, Historial general, entrada del 27-dic «¿Ha muerto MCP?…» como sugerencia: https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.t631bq4t3szr
- Los dos hooks, en `claude-config` (131f7f8 y 719d0b8). Se deshacen borrando `/usr/local/lib/z4-hook-video` o `z4-hook-mapa` y su `.json` en `/etc/claude-code/managed-settings.d/` (root).
- Errores en `errores.md`: el del vídeo, cerrado; «mapa incompleto antes de recomendar», cerrado el 27-dic, 21:08.
- `z4-cerebro-donde.py` enseña primero el resumen y lo decidido, por bloques (OK de Carlos, 27-dic, «1. OK»; commit «fix: el buscador del Cerebro enseña primero…»). Se deshace con `git revert` de ese commit. Probado en a2d99e92.

## Siguiente paso exacto
Nada en este chat: tarea terminada. La primera mejora, en un chat nuevo. Lo primero allí: comprobar si un script puede escribir en Google Docs como sugerencia y con qué cuenta firmaría.

## Espera a Carlos
- Nada.
