# Tarea: Zerebro autónomo — gerente de pendientes y Zeguridad

Chat: «Zerebro autónomo - gerente de pendientes y Zeguridad · a182c952», https://claude.ai/code/session_01RiKWLnA9sPDaZzJc9k1Led (`claude --resume a182c952-c491-5d98-bc2b-bc7f89757ac4`). Creado el 31-dic-2026, 18:07; actualizado el 1-ene-2027, 21:33. Último «Qué necesito de ti»: **[4]**; última letra de bloque: **N**.

Formato: leer ~/.claude/output-styles/z4-formato.md al retomar o tras compactar.

Protocolo de Drive y skill: **no existe** (buscado el 1-ene-2027; propuesto crearlo, lista [4]). Lo que hay en Drive, con enlaces: `pendientes-zeguridad.md`, entrada del 1-ene. Se registra en [Agentes IA](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit) (Índice → Chatbots con AI). Historial y detalle de cada paso: `.claude/pendientes-zerebro-autonomo.md`.

## Objetivo (Carlos, 31-dic-2026, ~18:05, literal)
- Este chat: «que tú como Fable actúes en esta sesión como un gerente de Z4 que por cada pendiente vaya ejecutando un Opus 5.6 alto (o si tú lo decides puedes hacerlo con Fable alto para determinadas tareas y luego cambiar a Opus 5.6 alto). Solo quiero que me molestes para firmar llaves, o crear tokens para que puedas ejecutar las tareas. Todo despacio, pensando mucho antes de actuar, con sabiduría, filosofía Z4, revisando el trabajo doblemente por si se escapa algo, con vía libre reglas Z4. Con pies de plomo al principio, pero decidiendo tú, como si fueras yo.»
- «Objetivo para Ya: que Zerebro opere todo el rato y solo. Que él nunca pare, excepto para respetar los límites de las cuotas, siempre máximo al 80 %. Él debe estar siempre entrando en las webs no VIP y pudiendo hacer mantenimiento, solucionar vulnerabilidades, etc. Además debe mejorarse a sí mismo. Debe dejar todo documentado y revisar de forma automática la documentación, que esté todo bien. Tiene que poder actuar y hacer todo solo, y que yo le pase tareas como si fuera el CTO, que no me pregunte todo. Le paso tarea, me hace alguna pregunta inicial y se pone con ello hasta que termine. Las decisiones tomadas me las cuenta cuando termine. Cuando no tiene urgencias ni pedidos, se pone a hacer las tareas pendientes que pueda hacer. No para, y si para es por el límite o porque no tenga nada; en ese caso, si no tiene nada, me avisa y me lo comunica.»
- Zeguridad: «Para que todo esto tenga sentido y sea seguro debo tener nuevo server para Zeguridad. Desde ahí Zeguridad puede entrar por ssh a Zerebro, pero no al revés. Y ver todo lo que hace. […] Por eso Zeguridad debe revisar siempre todo lo que hace Zerebro, siempre en busca de un posible error de seguridad, brecha, alguna acción que parezca maliciosa, etc.»
- Guardarraíles: «backup diario de Zerebro que él no pueda acceder. Quizá lo hace él y Zeguridad entra por ssh y lo sube a un Drive que no puede borrar nadie excepto yo. Hablo de GitHub + chats y demás. Todo.»
- Por qué: «Porque si no soy un embudo y avanzamos muy despacio.» (El texto entero está también en Agentes IA, entrada del 30-dic.)

## Aprobado por Carlos
- 31-dic, ~18:05: subagentes en la última versión de Opus con esfuerzo alto por cada pendiente, y Fable alto si lo decido yo. La herramienta solo admite «opus»; el inventario se firmó como Opus 5.5.
- **1-ene-2027, ~21:15, respuestas a [1], literal: «1. a / 2. OK / 3. OK».** (1) Se quedan seis límites: lo estructural lo decide él; lo irreversible, con OK; ningún correo sin OK; hz492 solo con él presente; cambios en las instrucciones, con OK; webs VIP fuera. (2) Vía libre reglas Z4: pendientes no VIP, no estructurales y no «Nunca», en agent-hz498 y servidores no VIP con acceso, más preparar Zeguridad. (3) Paso 1.
- **Mismo mensaje, reglas de este chat, literal:** «Antes de realizar cada tarea me tienes que preguntar y tb el orden»; «Una vez acabada o si hay dudas estructurales o urgentes/importantes, me escribes y me lo cuentas muy muy claro». Leído así (bloque G, sin corrección suya aún): él aprueba qué tarea y en qué orden; dentro de una tarea aprobada trabajo sin preguntar hasta acabar, salvo los seis límites.
- **Mismo mensaje, idea por valorar:** «hasta que exista Zeguridad como agente en un servidor independiente, sería bueno que simularas a un Zecretario, aunque seas tú, con otra sesión… O si quieres crear un Zeguridad como hicimos con Zentralita, de forma temporal». Leído «Zecretario» como «Zeguridad»; contestado en el bloque H: revisor ya (calidad, no seguridad) y usuario aparte en agent-hz498 como tarea de la lista, empezando por un script de root que copie los chats; decide él.

## Hecho
- 31-dic, 18:07-18:10: estado, prioridades y lo ya analizado leídos; fichero de tarea, línea en el estado, punto en prioridades y nota en `pendientes-zeguridad.md`.
- 1-ene-2027, 21:18-21:33: **Paso 1 cerrado, solo lectura.** Protocolo: no existe. Inventario de 102 pendientes (A 12, B 6, C 44, D 17, E 12, F 11) y revisión independiente, en `~/work/agent-hz498/20270101-zerebro-autonomo/` (`inventario.md`, `revision.md`). Resultado, cambios del revisor, propuesta de tanda 1, lista de firmas y fechas: `pendientes-zerebro-autonomo.md`, entrada del 1-ene.

## Cómo trabajo cada tarea aprobada
Un Opus alto la ejecuta (las largas o en servidores, en su chat con su fichero de tarea; las cortas, subagente de este chat, con `model` y esfuerzo escritos); otro Opus, sin mi conclusión, la revisa; se documenta en Drive; escribo a Carlos con lo hecho y lo decidido. De una en una. No pisar chats vivos (montón E). Antes de entrar en un servidor, skill `z4-accesos-servidor`.

## Siguiente paso exacto
Esperar la respuesta de Carlos a [4]. Con su OK a la tanda 1, empezar por la primera que apruebe (propuesta: 77, comprobar en GitHub que `sg_tanda.py`, `updraft.sh` y lo de 2f2d348 están subidos, antes del 5-ene, 10:23). Al dar el estado de cualquier punto, leer antes su bloque entero: el inventario leyó en parte los grandes.

## Lo que espera a Carlos
Lista [4]: (1) OK a la tanda 1 y su orden; (2) cuándo hace una sentada de firmas para B y cuáles; (3) Zeguridad temporal: a) revisor y usuario aparte como tarea (recomendada), b) solo revisor, c) solo script; (4) OK a crear el protocolo en Drive; (5) contestar la lista [48] del chat de SiteGround (TTL de muriblat antes del 3-ene, 10:00; dato del revisor, sin comprobar).

## Documentación en Drive
[Agentes IA → «1 ene 2027 Carlos (Claude) - Zerebro autónomo: gerente de pendientes, límites e inventario»](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.oxao3j9zqmx9), como sugerencia (1-ene, 21:3x; la escribió un subagente, que la releyó: 52 párrafos nuevos y ninguno cambiado; no releída por este chat). Texto: `~/work/agent-hz498/20270101-zerebro-autonomo/entrada-agentes-ia.md`. Al cerrar cada tarea, añadido o entrada nueva.

## Aparcado
- El motor para trabajar sin un chat abierto (servicio con cola y freno de cuota): después de Zeguridad.
- Cómo medir el 80 % de la cuota desde un script: sin comprobar.
