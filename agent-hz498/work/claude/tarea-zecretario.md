# Tarea: Zecretario (asistente privado de Carlos) y Asana
Chat: «Agentes IA arquitectura - visión global y Asana · 0c57475d» — https://claude.ai/code/session_01RiKWLnM3DgW6LHZDNtpTVf — `claude --resume 0c57475d-1ace-530b-a860-0c3bab1e7d25`
Formato: leer ~/.claude/output-styles/z4-formato.md al retomar o tras compactar. Última lista: [7]; última letra de bloque: B (30-dic; desde ahí, letras corridas: la siguiente es C).
Desde el 31-dic: antes de escribir en un Doc, `~/.claude/skills/z4-google-docs/edicion-directa.md` (el de Zecretario y Agentes IA, como sugerencia); al montar el VPS, `~/.claude/skills/z4-accesos-servidor/servidores.md`.
Regla nueva (30-dic, global D): «Ahorrarle tiempo a Carlos, no al revés»: antes de pedirle algo, buscar cómo hacerlo yo; si falta un medio, proponer el medio con su coste. Imágenes en Docs: la papelera no cierra el enlace público; se cierra con `~/claude-config/scripts/z4-drive-cerrar.py <ID>`. Las 8 imágenes de este chat (5 del 21-dic y 3 del 27-dic: `1oSuUhX6_BRsellABBBI1FDkZ149F4jGw`, `16nK4ZR5CQWq0o_4AXJJkKNoK20jUCKcd`, `1g6Y8wae6_xqh36ybpDybIDWZNW0XY2VV`) se compartieron con enlace y solo se mandaron a la papelera: comprobar si siguen abiertas (puede que ya estén entre los 44 del 30-dic).
Pendientes: `.claude/pendientes-zecretario-asana-y-vision-global-de-los.md` (desde el 29-dic, partido de `pendientes.md`). Documento: [Zecretario (agente IA)](https://docs.google.com/document/d/1eeXG4igTjcc70XKPacF1N19xY9hIVoeasOxld8hNUQQ/edit) (comentador: todo como sugerencia).

## Objetivo
Montar Zecretario (agente IA privado de Carlos, en un VPS aparte) para ordenar su Asana (empresa y personal en la misma cuenta) y, más adelante, su calendario.

## Aprobado por Carlos
- 21-dic: separar agentes por público y sensibilidad; Zecretario en un VPS propio, sin SSH con agent-hz498; Zeguridad después.
- 27-dic: documento propio para Zecretario; un agente ya (nada de fase 0 a mano), pero antes una copia de todo su Asana; Zecretario lo ve todo hasta que esté organizado; cuentas separadas pero una sola vista de calendario («la mejor solución aunque se tarde más»).
- 27-dic: copia = opción C, cada noche en el VPS de Zecretario; «que no pase eso por ti»: nada de su Asana ni su token por agent-hz498. Primero el VPS configurado con Codex dentro; después, el acceso a Asana.
- 27-dic: el puesto de los puntos nuevos de prioridades lo elige Claude («Para todos»; escrito en `prioridades.md`).
- 27-dic: medida del error = «A y C»: regla ampliada en el global, H (hecho), y control por diseño: a Zerebro se le corta el acceso al VPS antes de meter token o datos de Carlos.

## Hecho
- 21-dic: plan, croquis MVP y largo plazo, conversación de ChatGPT documentada en Agentes IA.
- 27-dic: todo movido al documento de Zecretario (sugerencias); entrada con la exportación de Asana (ayuda oficial); corrección del error; regla del global; `errores.md` cerrado; skill de imágenes actualizada.

## Siguiente paso
Contestar «¿qué modelo es el mejor para Zecretario, de ChatGPT o de Claude?» pensando sus competencias: verificar en fuentes oficiales los modelos que cita ChatGPT (Claude Opus 5.6, GPT-6.3 Astra), precios, planes y aislamiento. Decisión estructural: mapa, datos y vuelta atrás. Después, el VPS (decide Carlos cuál).

## Espera a Carlos
- Modelo (lista [5], 27-dic): recomendado GPT-6.3 Astra en Codex con su ChatGPT Plus (cuenta separada de Zerebro, voz nativa, ya pagado), prueba de 20 casos también con Opus 5.6 por una vía que no sea la cuenta Max de Zerebro. Verificado: Opus 5.6 y Sonnet 5.6 salieron el 21-dic ($4/$20 y $2/$10 por millón); GPT-6.3 Astra, el 11-dic ($8/$40). Con su decisión, documentarlo en el doc de Zecretario.
