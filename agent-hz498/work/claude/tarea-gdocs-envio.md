# Tarea: que `z4-gdocs-entrada.py` envíe él mismo a Google Docs
- Chat: «Google Docs script - Que envíe él mismo las entradas · 92aa80b5», https://claude.ai/code/session_01RiKWLjwzZvd5xPCex42U6B, `claude --resume 92aa80b5-6ae3-5d2e-aa53-6aa7a364ae6b`
- Creado el 27-dic-2026, 21:41. Último «Qué necesito de ti» usado: [7].
- Formato: leer ~/.claude/output-styles/z4-formato.md al retomar o tras compactar.
- Protocolo de Drive: no existe (herramienta interna). Skills: `z4-google-docs`, `z4-probar-scripts`.

## Objetivo
Que Claude no tenga que copiar a mano el lote que genera el script. Encargo de Carlos (27-dic): primero solo investigar, sin crear ni usar ninguna llave; enseñar opciones, coste y recomendación, y esperar su OK antes de montar nada.

## Ya decidido antes (15 y 18-dic; pendientes → «Cuenta de servicio para Docs», «Seguridad de esa cuenta» y «Piloto»)
Piloto con la cuenta de servicio aprobado el 15-dic, con la «puerta» antes; documento a documento, como Comentador, nunca la unidad entera.

## Medido (27-dic, transcripts del 6 al 27-dic)
- 578 envíos a 67 documentos, 2,56 M de caracteres; del script, 380 envíos y 2,24 M (88 %). 1,9 caracteres por token: ~1,18 M de tokens, ~33 $ (~10 $/semana, tarifa de Opus 5.5).
- Los 12 documentos con más envíos del script son el 73 %; Agentes IA solo, el 34 %.
- Del lote, 36 % es texto y el resto formato y estructura JSON.
- Errores del script: 32 de 380 (19 «Permission denied», 13 revisión anticuada); ninguno por copiar mal el JSON. No comprobado: si alguna copia cambió texto sin dar error.

## Comprobado
- La API de Docs admite sugerencias (`writeMode: SUGGEST`), disponible para todos desde el 30-sep-2026. Google no documenta con qué nombre firma una cuenta de servicio.
- Hooks: `updatedInput` cambia los argumentos de una herramienta; en modo auto, una llamada MCP cambiada sin `allow` puede rechazarse. Sin probar con conectores: `allowManagedHooksOnly` impide probar un hook sin instalarlo como root.
- Code Mode de Claude Code: experimental, apagado; en `claude -p` no se activa (probado); en sesión interactiva, sin probar (pide confirmación).

## Aprobado por Carlos
- 27-dic, «1. A»: hook que genera el lote y lo pone en la llamada del conector (sin llave, firma agent-claudina@); escribirlo y probarlo en local, sin instalar.

## Hecho (27-dic, 21:46)
- `scripts/z4-hook-gdocs.py` e instalador `agent-hz498/scripts/z4-instala-hook-gdocs.sh` (commit 10e0137) y control de horas futuras en `z4-gdocs-entrada.py` (dfbaa5e, OK del 20-dic). Deshacer: `git revert`.
- **Cambio frente a lo propuesto:** el hook NO aprueba la llamada (`allow`), así que el modo auto la sigue revisando. En 2.1.352 puede rechazar la primera llamada cambiada; lo corrige la 2.1.353 (registro de cambios).
- Pruebas: 36 casos del hook (lote idéntico al del script, uno de 249 KB, rutas y campos malos) e instalador con root simulado (3 pasadas y 4 fallos). Sin cubrir: Claude Code con el conector real.

## Instalado y prueba real (27-dic, 22:46-22:47)
- Instalado por Carlos (22:46); los tres ficheros, iguales a GitHub (`cmp`).
- Documento de prueba (OK de Carlos): https://docs.google.com/document/d/1GdcyoHOXvOkdmucvxsnbAACRJcFjwatjOqOCHWJAUQc/edit (Mi unidad de agent-claudina@, Carlos editor). Borrado el 29-dic. Entradas de prueba: `corta.md` y `larga.md` del scratchpad (se pueden rehacer).
- **El hook cambia la llamada del conector de claude.ai (comprobado: 15 peticiones puestas).** El modo auto de la 2.1.352 la rechaza: «a hook changed this call's input after auto mode reviewed it». No llegó nada al documento. No se reintentó.
- La 2.1.353 dice corregirlo. Sin comprobar: que con ella pase y que la revisión cubra el lote.
- Hasta entonces, las entradas se envían como siempre (lote en la llamada). No poner `z4_entrada`.

## Error cerrado (29-dic, 13:15)
- `z4-hook-mapa` pide la línea «Sin comprobar:» (commit 0001b2b): instalado y comprobado. Frase añadida al global (OK de Carlos, 29-dic). Medido antes: 173 recomendaciones en 7 días, 11 con la línea.
- Lo de qn4 sobre el hook de Docs se pregunta en qn6.

## Carlos descarta la lista (29-dic, 13:41)
- «yo no voy a estar haciendo eso, es más trabajo para mí… Debes ahorrarme trabajo, no darme más»; pide pensarlo de nuevo: qué harían las grandes empresas y los profesionales.
- Medido (29-dic): del lote de la entrada larga (50 KB, 288 peticiones), el 84 % es formato; envío medio, 5,9 KB (≈0,09 $). El hook lleva copias propias del script: cada cambio del script obliga a Carlos a reinstalar (línea 10 del instalador).
- Guía de Anthropic (4-nov-2025, leída el 29-dic): https://www.anthropic.com/engineering/code-execution-with-mcp. La vía de fondo es que un código llame al conector («code mode»), con su coste de aislamiento.
- Recomendado en qn7: dejar de construir; seguir copiando el lote; el hook queda instalado sin usar y se retira junto con otra instalación de root; retomar cuando «code mode» sea estable (pendientes → «MCP y «code mode»»).

## Cerrada (29-dic-2026, 13:58)
- Carlos (qn7): «OK, por favor deja documentada el problema, la decisión y el porqué. Y cierra, borra docu de prueba, etc.»
- No se automatiza: Claude sigue copiando el lote; hook instalado sin usar. Documentado en Agentes IA (sugerencia, comprobada: 70 párrafos): https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.eos8qnak6aba. Borrador: `agent-hz498/20261229-gdocs-envio/entrada-agentes-ia.md`.
- Documento de prueba, en la papelera de Drive (agent-claudina@).
- Siguiente paso: nada en este chat. Lo que queda, en pendientes → «MCP y «code mode»».

## Prueba con la 2.1.358 (27-dic, 23:07-23:08; Carlos: «instala la nueva versión, no?»)
- `claude install 2.1.358` (solo usuario agent; ni Zentralita ni los chats abiertos). El actualizador volvió solo a la 2.1.352 en menos de 2 min, por el canal «stable». No hay nada que deshacer.
- `claude -p`, entrada corta (15 peticiones): entró a la primera; quedó bien en el documento.
- Sesión interactiva, entrada larga (288 peticiones): **rechazada** con el mismo mensaje, y «too long to quote». Sin separar si decide el tamaño o el tipo de sesión.
- Error mío: dije que la opción de cambiar de versión afectaba a todas las sesiones y a Zentralita sin comprobarlo.

## Pasos de antes (hecha la instalación)
Carlos instala (copia congelada en `/usr/local/sbin/z4/gdocs-20261227/`). Después: comprobar `cmp` con el commit, probar en un documento de prueba (llamada con `z4_entrada`, ver si llega el lote y si el modo auto la rechaza), y luego la skill `z4-google-docs` (con OK), Agentes IA y quitar «Pendiente» de la skill.
