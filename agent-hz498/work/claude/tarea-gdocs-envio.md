# Tarea: que `z4-gdocs-entrada.py` envíe él mismo a Google Docs
- Chat: «Google Docs script - Que envíe él mismo las entradas · 92aa80b5», https://claude.ai/code/session_01RiKWLjwzZvd5xPCex42U6B, `claude --resume 92aa80b5-6ae3-5d2e-aa53-6aa7a364ae6b`
- Creado el 27-dic-2026, 21:41. Último «Qué necesito de ti» usado: [2].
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

## Siguiente paso exacto
Carlos instala (copia congelada en `/usr/local/sbin/z4/gdocs-20261227/`). Después: comprobar `cmp` con el commit, probar en un documento de prueba (llamada con `z4_entrada`, ver si llega el lote y si el modo auto la rechaza), y luego la skill `z4-google-docs` (con OK), Agentes IA y quitar «Pendiente» de la skill.
