# Analítica de las sesiones de Claude Code (19-dic-2026)

Sesión de origen: «Forma de trabajar - relevos, formato y autonomía · 5f08a294», https://claude.ai/code/session_01RiKWLjNyU7mPHgVJt32eTh.
Para qué: medir cuánto cuestan los relevos, las compactaciones y las retomadas en frío, y volver a medir con lo mismo cuando cambie la forma de trabajar.

## Cómo se ejecuta
En una carpeta temporal (el paso 1 deja ahí `ses.pkl`, que lleva texto de las conversaciones: **no se sube ni se copia**):

    cd "$(mktemp -d)" && cp ~/claude-config/agent-hz498/20261219-analitica-sesiones/*.py . \
      && python3 -I 1-extraer.py && python3 -I 2-volumen-arranque.py && python3 -I 3-compactaciones-recargas.py && python3 -I 4-relevos-titulos-preguntas.py

Solo lee `~/.claude/projects/-home-agent-work/*.jsonl` (sin subagentes). El paso 4 enseña por pantalla el arranque de algunos primeros mensajes: no guardar esa salida en el repo.
Precios (USD por millón, de la skill `claude-api`, caché del 3-nov-2026): Opus 5.5 4/20, escritura de caché 5 (5 min) y 8 (1 h), lectura 0,20; Fable 5.2 8/40, escritura 10 y 16, lectura 0,20.

## Cifras base: 6-dic 03:49 a 19-dic 15:10 (14 días)
- 202 sesiones, 12.480 llamadas, 1.216 $ a precio de API (Opus 5.5: 1.127 $; Fable 5.2: 85 $). Reparto: escritura de caché 41 %, lectura de caché 38 %, salida 21 %.
- Sesiones nuevas: 14 al día de media (32 el 10-dic, 30 el 18-dic). Mensajes de Carlos por sesión: mediana 3,5; 62 sesiones con 1 o 2.
- Arranque (Opus): contexto de la 1.ª llamada 94k tokens (mediana), 0,37 $; primer turno 1,00 $.
- Cómo empiezan (por el primer mensaje, orientativo): relevo 77 sesiones (538 $), otra 79, tareas de Telegram o bandeja 30, terminal 16.
- Relevo: el último turno de la sesión que lo entrega cuesta 1,27 $ (mediana; contexto 262k) y el primer turno de la nueva 1,33 $ (queda en 140k): 2,6 $ de mediana, 3,4 $ de media.
- Compactaciones: 54 en 19 sesiones (52 automáticas, 22 de ellas «en reposo»; 2 manuales). Contexto antes 243k (mediana; 205k-406k) y después 108k. Coste: 0,75 $ medidos en la 1.ª llamada posterior + unos 0,15 $ estimados del resumen (esa petición no está en estos transcripts).
- Recargas de caché tras más de 1 h parada: 133, 150 $ (mediana 131k tokens y 1,06 $ cada una). Por cambio de modelo: 6, 12 $.
- Lectura de caché por llamada según contexto: 0,031 $ (120-200k), 0,047 $ (200-300k), 0,066 $ (300-400k).
- Contexto máximo por sesión: mediana 215k; 111 pasan de 200k y 50 de 275k.
- `sync.sh --si`: 357 veces; `--pendientes`: 90; `git commit`: 178.
- «Qué necesito de ti»: 847 bloques, 2.594 puntos; cerca del 45 % hablan de organización (por palabras clave: orientativo).
- Títulos: ninguna sesión tiene más de un título automático; `set_session_title` se usó 8 veces (una por sesión).

## Lo que no mide
- Las peticiones de fuera de la conversación principal (resúmenes de compactación, títulos, subagentes).
- El % del límite del plan: solo el equivalente a precio de API.
- Las clasificaciones por texto (relevo, organización) son por patrones: margen de error de un 20 %.

## Corrección del 19-dic-2026 (tarde): compactaciones por tipo de sesión
`python3 -I 5-compactaciones-por-tipo.py` (lee los transcripts; no necesita `ses.pkl`).
- De las 54 compactaciones de arriba, 49 son de tareas `tg-*` (ventana de 275k: saltan a unos 242k trabajando, o en reposo a los 55 min con más de 200k) y 5 de chats abiertos en la app: 2 a mano y 3 automáticas, las tres mientras el chat corría recuperado en terminal.
- Mientras los sirve la app (`claude remote-control`, Claude Code 2.1.332, «auto» = ventana de 1M), ningún chat se compactó solo: 31 pasaron de 300k y 8 de 367k; máximo, 491k.
- La cifra «compactan a unos 245k» vale solo para las `tg-*`.
