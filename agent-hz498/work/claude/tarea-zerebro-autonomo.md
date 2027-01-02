# Tarea: Zerebro autónomo — gerente de pendientes y Zeguridad

Chat: «Zerebro autónomo - gerente de pendientes y Zeguridad · a182c952», https://claude.ai/code/session_01RiKWLnA9sPDaZzJc9k1Led (`claude --resume a182c952-c491-5d98-bc2b-bc7f89757ac4`). Creado el 31-dic-2026, 18:07; actualizado el 2-ene-2027, 20:08. Último «Qué necesito de ti»: **[11]**; última letra de bloque: **AP**.

Formato: leer ~/.claude/output-styles/z4-formato.md al retomar o tras compactar. Desde el 2-ene-2027 la lista final va siempre como «Resume preguntas» (dos frases por punto, entendible sola) y la pregunta se escribe una sola vez, en la lista; el bloque acaba en «→ Punto N».

Protocolo de Drive: [Protocolo - Zerebro autónomo: gerente de pendientes y revisión](https://docs.google.com/document/d/1K7CBZT_-ire50CqTMLM7tvEtByaSpBAkN3sPNnhQDG0/edit) (creado el 1-ene-2027, 22:51; leerlo entero al retomar; en él se edita directamente lo escrito por este chat; no validado por Carlos). Skill: no hay. Idea y enlaces: [H1 en Agentes IA](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.f61xmgdqjm2). Historial y detalle de cada paso: `.claude/pendientes-zerebro-autonomo.md`.

## Objetivo (Carlos, 31-dic-2026, literal en [Agentes IA, H1](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.f61xmgdqjm2) y en la entrada del 30-dic)
Que Fable actúe como gerente de Z4 y, por cada pendiente, ejecute un Opus alto; molestarle solo para firmas y tokens; despacio, con Filosofía Z4, revisando doble, «decidiendo tú, como si fueras yo». Fondo: Zerebro opera solo y sin parar (máximo 80 % de cuota) en webs no VIP, se mejora y documenta. Condición: Zeguridad en servidor propio que entra por SSH en Zerebro y nunca al revés, y copia diaria que Zerebro no pueda tocar. Motivo: «si no soy un embudo y avanzamos muy despacio».

## Aprobado por Carlos
- 31-dic, ~18:05: subagentes en la última versión de Opus con esfuerzo alto por cada pendiente, y Fable alto si lo decido yo. La herramienta solo admite «opus»; el inventario se firmó como Opus 5.5.
- **1-ene-2027, ~21:15, respuestas a [1], literal: «1. a / 2. OK / 3. OK».** (1) Se quedan seis límites: lo estructural lo decide él; lo irreversible, con OK; ningún correo sin OK; hz492 solo con él presente; cambios en las instrucciones, con OK; webs VIP fuera. (2) Vía libre reglas Z4: pendientes no VIP, no estructurales y no «Nunca», en agent-hz498 y servidores no VIP con acceso, más preparar Zeguridad. (3) Paso 1.
- **Mismo mensaje, reglas de este chat, literal:** «Antes de realizar cada tarea me tienes que preguntar y tb el orden»; «Una vez acabada o si hay dudas estructurales o urgentes/importantes, me escribes y me lo cuentas muy muy claro». Leído así (bloque G, sin corrección suya aún): él aprueba qué tarea y en qué orden; dentro de una tarea aprobada trabajo sin preguntar hasta acabar, salvo los seis límites.
- **Mismo mensaje:** idea de simular un Zecretario o un Zeguridad temporal; contestado en el bloque H y decidido por él el 1-ene, 22:35 (opción a: revisor ya y usuario aparte como tarea de la lista).

- **1-ene-2027, ~22:35, respuestas a [4] y al bloque G (literal en pendientes, entrada del 1-ene, 22:51):** empezar tarea a tarea y después por tandas; «con el rodaje veremos» si basta una vez cada 24 h; «necesito que seas mi consigliere crítico… me rijo por lógica, razonamientos, argumentos y data-driven»; «que las cosas se hagan bien, excelentes, no rápidas… máximo estructural». Antes de cada tanda, resumen y contexto de cada tarea. Revisor ya y usuario aparte en agent-hz498 como tarea de la lista. OK a crear el protocolo, con H1 en Agentes IA y enlace en el Índice General; ese patrón (modular y doblemente enlazado) va a la skill y a la wiki de documentar.
- **2-ene-2027, ~16:35 (literal en pendientes):** los hitos de la escalera los propongo yo y él dice si se pasa; decisiones estructurales juntas **una vez al día**; criterio de orden OK, **se revisa el 9-ene**; cambios en webs ya existentes de Z4, **desde las 20 h** (webs nuevas, preguntar); cada tarea de una tanda, con letra minúscula; no pedirle lo que puedo hacer yo o un subagente, ni cosas menores (índices) cada vez; su bucle plan → rodaje → mejora va a la Filosofía tras mi análisis.

## Hecho
- 31-dic, 18:07-18:10: estado, prioridades y lo ya analizado leídos; fichero de tarea, línea en el estado, punto en prioridades y nota en `pendientes-zeguridad.md`.
- 1-ene-2027, 21:18-21:33: **Paso 1 cerrado, solo lectura.** Protocolo: no existe. Inventario de 102 pendientes (A 12, B 6, C 44, D 17, E 12, F 11) y revisión independiente, en `~/work/agent-hz498/20270101-zerebro-autonomo/` (`inventario.md`, `revision.md`). Resultado, cambios del revisor, propuesta de tanda 1, lista de firmas y fechas: `pendientes-zerebro-autonomo.md`, entrada del 1-ene.

## Cómo trabajo cada tarea aprobada
Un Opus alto la ejecuta (las largas o en servidores, en su chat con su fichero de tarea; las cortas, subagente de este chat, con `model` y esfuerzo escritos); otro Opus, sin mi conclusión, la revisa; se documenta en Drive; escribo a Carlos con lo hecho y lo decidido. De una en una. No pisar chats vivos (montón E). **Nunca cierro un mensaje con «sigo» sin nada en marcha** (error del 2-ene): o el trabajo siguiente ya está lanzado en segundo plano y lo nombro, o digo «paro aquí hasta…». **Todo encargo a un agente lleva tope de memoria** (`bash -c 'ulimit -v 1200000; …'`) y como mucho 8 procesos a la vez: el 2-ene, 18:15, un agente mío agotó la memoria y tiró Remote Control 1 h 43 min. Antes de entrar en un servidor, skill `z4-accesos-servidor`.

## Siguiente paso exacto (estado: 2-ene-2027, 20:08)
Tanda 1 aprobada entera (2-ene, ~16:35), de una en una y con informe tras cada una; sigo sin esperar su «sigue». Detalle de cada paso: `pendientes-zerebro-autonomo.md`; informes de los agentes: `~/work/agent-hz498/20270101-zerebro-autonomo/tarea-*.md`.
- **a) cuota:** `z4-cuota.py` corregido y subido (9f31548; 107 pruebas). NO mide nada: `allowManagedHooksOnly` de `/etc/claude-code` anula la `statusLine` del usuario. Espera la decisión de Carlos (punto 3). Si elige la política: crear `z4-instala-cuota-barra.sh` (contenido en `tarea-a-correccion.md`), revisor y orden única.
- **b) GitHub:** medido y verificado: no falta ningún commit; 45 borradores sin commit rescatados en `borradores-copia-29dic/`; el temporizador del 5-ene no se toca. Vigía `z4-claude-config-vigia` escrito (4 ficheros sin commit en `~/claude-config/agent-hz498/scripts/`, 51 pruebas); revisado (2-ene-2027, 20:18, `tarea-b-vigia-revision.md`: instalable tras corregir G1, G2, G3, M1, M2 y B1); **su autor lo está corrigiendo (agente reanudado; decidido: avisa solo de lo nuevo, con recordatorio cada 3 días)**. Después: leer su apartado «Correcciones tras la revisión», pasar yo las pruebas con `ulimit -v`, instalar (órdenes en `tarea-b-vigia.md`), mensaje de prueba real, commit, línea en `estado.md`, fila en la skill `z4-avisos` (es cambio de skill: con OK) y Agentes IA.
- **c a k:** sin empezar (c copia diaria; d prioridades, con el vigía de OVH parado que `estado.md` da por activo; e Z4 Servers y la celda; f vigía sin tarea; g soporte@; h fichas; i Zeguridad temporal; j `z4-caida-comprobar`; k hora futura en `sync.sh --si`, con el fallo de `z4_fechas.py` que lee «27-dic» como 2027). Fichas: `tanda1-fichas.md`.
- **l) propuesta (punto 4):** tope de memoria y relanzado de Remote Control.
- **Hecho el 2-ene:** aviso del 9-ene programado (`z4-aviso-programado`, 10:12) y cuatro chats de terminal avisados de las reglas nuevas. **Sin hacer de lo aprobado:** Drive (bucle en Cultura de empresa; dos sugerencias en la wiki; reglas del 2-ene, norma del «sigo» y tope de memoria en el protocolo; fila en el Inventario; tareas a y b en Agentes IA).

## Lo que espera a Carlos (lista [11], sin contestar)
1. (AE) Decide: «sigo» sin nada en marcha: a) control automático solo si se repite (recomendado) o b) ya, con root.
2. (AG) ¿OK? a que `z4-cerebro-donde.py` avise de que la política gestionada anula hooks, `statusLine` y `fileSuggestion` del usuario.
3. (AG) Decide el origen del dato de la cuota: a) `statusLine` en la política, instalada por él como root (recomendado) o b) cálculo aproximado desde los registros.
4. (AL) ¿OK? a añadir la tarea l tras la b.
No pedirle: la lista [48] del chat «SiteGround Cloud 1 y 2 · b7894b34»; índices de documentos (en lote). Celda con contraseña: hoja «[DEPRECATED] Config SSH Webs» `1O6Z-E2Nve2NV46OkxAJCd_KggIQzSVJ_OpbEDRfAWoc`, pestaña «Config SSH», columna D, filas 250-260; puedo leerla y borrarla yo (tarea e, sin prisa; el modo auto bloqueó la lectura).

## Documentación en Drive
Protocolo, H1 en Agentes IA, viñeta en el Índice General y registro ([entrada del 1-ene](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.oxao3j9zqmx9)), enlazados entre sí (1-ene, 22:51; comprobado). Lo de Agentes IA y el Índice, como sugerencia. Al cerrar cada tarea: entrada nueva en el Historial general que enlace al H1, y el paso que falte, al protocolo. Textos en `~/work/agent-hz498/20270101-zerebro-autonomo/`.

## Aparcado
- El motor para trabajar sin un chat abierto (servicio con cola y freno de cuota): después de Zeguridad.
- Cómo medir el 80 % de la cuota desde un script: sin comprobar.
