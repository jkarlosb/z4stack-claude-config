# Tarea: Zerebro autónomo — gerente de pendientes y Zeguridad

Chat: «Zerebro autónomo - gerente de pendientes y Zeguridad · a182c952», https://claude.ai/code/session_01RiKWLnA9sPDaZzJc9k1Led (`claude --resume a182c952-c491-5d98-bc2b-bc7f89757ac4`). Creado el 31-dic-2026, 18:07. Último «Qué necesito de ti»: **[1]**; última letra de bloque: **F**.

Formato: leer ~/.claude/output-styles/z4-formato.md al retomar o tras compactar.

Protocolo de Drive y skill: **sin buscar aún en el Índice General ni en el Inventario de protocolos y skills** (es el Paso 1). En local no hay protocolo de «operación autónoma» ni de Zeguridad; solo `pendientes-zeguridad.md` (21-dic).

## Objetivo (Carlos, 31-dic-2026, ~18:05, literal)
- Este chat: «que tú como Fable actúes en esta sesión como un gerente de Z4 que por cada pendiente vaya ejecutando un Opus 5.6 alto (o si tú lo decides puedes hacerlo con Fable alto para determinadas tareas y luego cambiar a Opus 5.6 alto). Solo quiero que me molestes para firmar llaves, o crear tokens para que puedas ejecutar las tareas. Todo despacio, pensando mucho antes de actuar, con sabiduría, filosofía Z4, revisando el trabajo doblemente por si se escapa algo, con vía libre reglas Z4. Con pies de plomo al principio, pero decidiendo tú, como si fueras yo.»
- «Objetivo para Ya: que Zerebro opere todo el rato y solo. Que él nunca pare, excepto para respetar los límites de las cuotas, siempre máximo al 80 %. Él debe estar siempre entrando en las webs no VIP y pudiendo hacer mantenimiento, solucionar vulnerabilidades, etc. Además debe mejorarse a sí mismo. Debe dejar todo documentado y revisar de forma automática la documentación, que esté todo bien. Tiene que poder actuar y hacer todo solo, y que yo le pase tareas como si fuera el CTO, que no me pregunte todo. Le paso tarea, me hace alguna pregunta inicial y se pone con ello hasta que termine. Las decisiones tomadas me las cuenta cuando termine. Cuando no tiene urgencias ni pedidos, se pone a hacer las tareas pendientes que pueda hacer. No para, y si para es por el límite o porque no tenga nada; en ese caso, si no tiene nada, me avisa y me lo comunica.»
- Zeguridad: «Para que todo esto tenga sentido y sea seguro debo tener nuevo server para Zeguridad. Desde ahí Zeguridad puede entrar por ssh a Zerebro, pero no al revés. Y ver todo lo que hace. Esto es así porque Zerebro es más vulnerable que Zeguridad al tratar con archivos infectados de servidores. Además un fallo de Zerebro es más gordo y grave. Por eso Zeguridad debe revisar siempre todo lo que hace Zerebro, siempre en busca de un posible error de seguridad, brecha, alguna acción que parezca maliciosa, etc.»
- Guardarraíles que Zerebro no pueda saltarse: «backup diario de Zerebro que él no pueda acceder. Quizá lo hace él y Zeguridad entra por ssh y lo sube a un Drive que no puede borrar nadie excepto yo. Hablo de GitHub + chats y demás. Todo.»
- Por qué: «Porque si no soy un embudo y avanzamos muy despacio.»
- Antes de empezar pidió: «dime si entiendes esto… si lo ves claro, si podemos empezar a trabajar a destajo».

## Alcance
- Sin confirmar por Carlos (pregunta 2 de [1]): pendientes de `prioridades.md` que no sean VIP, estructurales ni «Nunca», en agent-hz498 y en los servidores no VIP donde ya hay acceso; y preparar Zeguridad (mapa de opciones; decide él).

## Aprobado por Carlos
- 31-dic, ~18:05: subagentes en la última versión de Opus con esfuerzo alto por cada pendiente, y Fable alto si lo decido yo (cita arriba). La herramienta solo admite «opus», no una versión: «Opus 5.6» sin comprobar.

## Hecho
- 31-dic, 18:07: leídos `estado.md`, `prioridades.md`, `pendientes-zeguridad.md`, `pendientes-copia-de-agent-hz498.md` y `tarea-gestor-pendientes.md`. Fichero de tarea, línea en el estado, añadido en `pendientes-zeguridad.md` y punto en `prioridades.md`.

- 31-dic, 18:10: mirado lo ya analizado (`z4-cerebro-donde.py`; ficha de PR, que cuadra). Completa el diseño (bloque F):
  - Drive no tiene rol de «solo subir»: Colaborador no manda a la papelera, pero sí edita lo subido (versión anterior 30 días o 100 versiones); Google Cloud Storage `objectCreator` sí lo da. B2, como se explicó, Carlos no lo ve. Medido hoy en `.claude/tarea-copias-drive-llaves.md` (chat «Copias en Drive · 02db01a3»): la copia de Zerebro debe seguir sus 4 reglas (una llave, solo su carpeta, solo sube, borrar con su huella), no un diseño aparte.
  - «Regla de dos» antes de crear cada agente (`pendientes-mcp-y-code-mode.md`, punto 4, sin decidir): Zeguridad debe pasarla. Investigación del 20-dic (`pendientes-otros-agentes-ia-por-rol.md`, línea 20): los filtros no bastan; identidad propia, mínimo privilegio y credenciales cortas.
  - «Reducir el consumo de Claude» (medidas A-F, espera a Carlos): trabajar sin parar lo adelanta. Subagentes, siempre con `model` explícito.
  - Hoy hay chats vivos con tarea propia (copias en Drive, Solid, iosxtreme y smarttvnoticias, SSH, gestor de pendientes, SiteGround, protocolo de migraciones): el inventario del Paso 1 marca qué pendiente lleva otro chat; no se pisa.

## Lo que choca con lo escrito (dicho a Carlos en el bloque B)
- 21-dic (`pendientes-zeguridad.md`): Zeguridad «una vez que ya tengamos a Zecretario funcionando…» y «con scripts y vigías, no con otro agente permanente». 31-dic: servidor propio y revisión continua, y la quiere ya.
- «decidiendo tú, como si fueras yo» y «solo… firmar llaves o crear tokens» frente a: lo estructural lo decide Carlos también en vía libre; lo irreversible con OK; ningún correo sin OK; hz492 solo con él presente; cambios en las instrucciones con OK; vía libre de un solo servidor.
- agent-hz511 ya tiene dueño (Zecretario, Carlos, 31-dic, 15:13): Zeguridad necesita un servidor nuevo.

## Siguiente paso exacto
Esperar la respuesta de Carlos a [1]. Con su sí: Paso 1, buscar protocolo en el Índice General e inventario de pendientes en cuatro montones (lo hago solo / necesita firma o token / estructural, VIP o Nunca / espera a un tercero), y pedirle todas las firmas y tokens de una vez.

## Lo que espera a Carlos
Lista [1]: (1) qué límites siguen en pie; (2) objetivo y alcance de la vía libre; (3) OK al plan de arranque.

## Documentación en Drive
Nada todavía.

## Aparcado
- El motor para que Zerebro no pare sin un chat abierto (servicio en agent-hz498 con cola de pendientes y freno de cuota): después de Zeguridad y de los guardarraíles.
