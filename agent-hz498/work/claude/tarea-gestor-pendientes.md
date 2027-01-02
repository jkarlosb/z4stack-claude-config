# Tarea: gestor de tareas pendientes (lista y prioridades)

Chat: «Gestor de tareas pendientes · 322057bf», https://claude.ai/code/session_01RiKWLnC1Ed5UCLhzgm7pni (`claude --resume 322057bf-4783-501e-9443-c3ebf2704706`). Creado el 22-dic-2026, 13:5x (hasta entonces este chat no tenía fichero de tarea). Último «Qué necesito de ti»: **[38]** (contestada entera); última letra de bloque: **X** (corridas todo el chat, 31-dic).

Formato: leer ~/.claude/output-styles/z4-formato.md al retomar o tras compactar. Desde el 2-ene-2027: la pregunta va una sola vez, en la lista final, escrita como «Resume preguntas» (dos frases, se entiende sola, con enlace); el bloque acaba en «→ Punto N».

## Objetivo
Llevar la lista de pendientes y su orden (`.claude/prioridades.md`), apuntar lo que Carlos pide y abrir cada tarea en su propio chat. Aquí no se hacen las tareas de la lista.

## Cómo se trabaja aquí (dicho por Carlos)
- El orden lo decide Carlos; ante la duda, se le pregunta el puesto. Todo pendiente tiene que estar en la lista (20-dic).
- Lo obvio no se pregunta (22-dic): un bloque ya cerrado y con su registro en Drive se quita y se cuenta; si el puesto le da igual, lo elijo yo.
- Cada punto empieza por el problema y el objetivo, en una o dos frases (20-dic). Las tareas van agrupadas; ninguna se queda fuera (20-dic).
- «Ábreme la tarea X»: skill `z4-recuperar-chat`. Chat nuevo, con `z4-abre-chat.sh` (pone el id en el título; última versión de Opus en alto por defecto). Tareas `tg-*`: leer antes el último mensaje de su ficha.
- Desde el 29-dic (20:0x), cada bloque vive en `.claude/pendientes-<nombre>.md`; `pendientes.md` es solo el buzón de Telegram. Tarea nueva = fichero nuevo y su punto en `prioridades.md`. Buscar un bloque: `grep -l '^## <título>' .claude/pendientes-*.md`, y leerlo de disco antes de editarlo.
- Regla nueva del global (sección D, 30-dic), «Ahorrarle tiempo a Carlos, no al revés»: antes de pedirle que haga algo, buscar cómo hacerlo nosotros; si falta un medio, proponerle el medio con su coste, no la tarea.
- Al cambiar la lista: `python3 ~/claude-config/scripts/z4_prioridades.py` (0 sin puntero) y `sync.sh --trozos`, solo lo mío.

## Aprobado y hecho
- 20-dic: índice `prioridades.md` y agrupación por tareas.
- 21-dic: menciones de Telegram (regla en `telegram.md` y Zentralita; vigía de soporte@); documentado en Agentes IA. Falta verlo con una respuesta real a un correo de Carlos.
- 21-dic: puestos de la copia de la documentación de Drive (5), gestor de contraseñas (primero de «Accesos y credenciales»), copias de las webs a Drive a salvo de una web infectada (primero de la 2) y VPN o lista de IPs (desaparcado, después de «Continuidad de agent-hz498»).
- 21-dic: abierto el chat «IAP migración · 89990c12». Carlos no quiere subirle el esfuerzo a alto (22-dic).
- 21 y 22-dic: id en el título: `z4-abre-chat.sh` y hook `z4-titulo-id` nuevo, instalado por Carlos el 22-dic a las 13:47 (igual al repo, 14 de 14).
- 22-dic: línea de modelo y esfuerzo en `z4-recuperar-chat` («la última versión de Opus», no estricta).
- 24-dic: bloque «Sin ordenar aún» en la lista (compra de dominios con IA, ruleta, blockchain); falta que Carlos diga problema, objetivo y puesto.
- 24-dic: reabierta la tarea del correo de Dinahosting con el OK de Carlos (qn19); vigía de soporte@ corregido e instalado (2354a05). Falta que Carlos escriba «cierra» en su tema de Telegram.
- 27-dic: Carlos retoma Zecretario y Asana en su chat del 21-dic (0c57475d, seguía abierto); enlace pasado.
- 27-dic: reabierto el chat «SiteGround panel… (ticket 5191488) · f39f9f5b» (tmux `chat-f39f9f5b`).
- 27-dic, 21:0x: reabierta la tarea `20261224-0157-caida-corner-salud` para la respuesta de SiteGround al ticket 5196599.
- 29-dic: plan para partir `pendientes.md` en `.claude/tarea-partir-pendientes.md`; OK de Carlos con vía libre ([21]) y un solo índice, `prioridades.md`. Lo ejecuta otro chat (enlace en ese fichero), no este. Partido el 29-dic (55406d9), comprobado desde aquí a las 20:08: 81 ficheros, `z4_prioridades.py` sin avisos.
- 30-dic, 13:57: venta de equipate77 encargada a Aida como responsable (tema 933, tarea `20261220-1750-equipate77-correo-venta`). Las respuestas reabren esa tarea, no este chat. Error mío: Aida está de vacaciones hasta el 7-ene (`errores.md`, 30-dic).
- 30-dic, lista [22] contestada: ni control de ausencias ni adelantar datos con Nuria; se espera a Aida. Retirada la edición del mensaje 1568 y recordada a Zentralita su regla «Avisos de permiso» (contexto en cada permiso).
- 30-dic, 18:4x: repaso de temas de Telegram con Zentralita (Carlos, según ella: vía libre). Le he dado la lista: 15 se quedan, 16 se cierran, más 4 tareas sin tema y los ya cerrados. Hecho por ella y contado a Carlos en el General (mensaje 1607). Añadida a la lista la caída de z4studios.com del 28-dic, que no estaba.

## Siguiente paso
31-dic, 02:28: Carlos contesta OK a los cuatro puntos de [28]. Marcar aquí lo hecho:
- [x] Vigía del VPS-1 de Corner: **parado el 31-dic a las 15:10** (Carlos, 15:13, en el chat «SSH poscuántico · a85452be»: Corner va en el VPS-2 `pr-cornersalud-hz514` y Zecretario en agent-hz511). Nada que esperar.
- [x] J: `z4-logs` + ACL instalados en z4studios-com-hz455 (31-dic, 02:30; probado con `agent`). Copia de la ACL de antes en `/root/z4-copias/acl-logs-antes-20261231.txt`. Causa del 28-dic: el escáner 195.178.110.155 (1.971 peticiones de 16:43 a 16:48; ninguna con éxito) y solo 4 procesos PHP.
- [x] J: documentado en Sysadmin - Z4 STUDIOS (sugerencia, 31 dic), ficha y pendientes. Celda de Z4 Servers y enlace en WEB - Z4 STUDIOS, hechos.
- [x] H (31-dic, 02:3x; mantenimiento como sugerencia, migración en edición directa): regla «web sin `uploads`, con su base de datos, más 10 GB» en Protocolo de migración 0.2, Protocolo de mantenimiento («Comprobar espacio en disco») y `pendientes-migracion-de-iap-a-iap-hz512.md` («Límite de disco»).
- [x] K: regla puesta en `z4-incidente`. Línea en Agentes IA y aviso a Zentralita, hechos.
- L: pregunta nueva, freno a los escáneres en z4studios.com (`prioridades.md`).
- Lista [33], contestada por Carlos el 31-dic, 15:1x: `backups` en `z4-logs` de todas las webs de z4stack (falta ponerlo en z4studios-com-hz455 e iap-hz512 con el root de otra tarea); sin recuento en el script; freno a escáneres con aviso por Telegram el 3-ene-2027, 10:05; lectura de registros en staging, foros y resources, pospuesta; VPS-1 de Corner, lo sabe y avisará; hook `z4-hook-resume` aprobado, escrito y probado: instalado por Carlos el 31-dic a las 17:42 y visto saltar. **Carlos, 31-dic, 18:0x: «ok a» = regla «quién actúa» en `z4-formato.md` y en su documento de Drive (las escribo yo) y hook que lo compruebe (`z4-hook-quien`; lo instala él con tres órdenes). Hecho a las 18:0x: regla en los dos sitios, hook subido y entrada en Agentes IA. Instalado por Carlos a las 18:08, igual al repo y visto saltar en una sesión de prueba; error cerrado y Agentes IA al día. Lista [36] contestada: ejemplo del documento de Formato corregido (OK de Carlos). Nada en curso.** Lista [35] (17:4x): esperaba OK a la medida del error de la pregunta poco clara de [34] (`errores.md`): regla «quién actúa» en `z4-formato.md` y hook que la compruebe.

- [x] 1-ene-2027: control `z4-hook-vigias` (OK de Carlos), instalado por él a las 21:06 y visto saltar; error del vigía de VPS cerrado. Documentado en Agentes IA. Nada en curso.

## A la espera (antes de decir cómo está, ejecutar la comprobación: otros chats lo cambian)
- `backups` en `z4-logs` de z4studios-com-hz455 e iap-hz512, con el root de otra tarea: `ssh z4studios-com-hz455 'sudo -n z4-logs backups | tail -1'`.
- Aviso del freno a los escáneres, 3-ene-2027, 10:05: `systemctl --user list-timers 'z4-aviso-freno*'`.

## Falta por ver
- Nada. El « · id» en un chat nuevo de la app, visto por Carlos el 22-dic, 14:1x («Uso del grupo de urgencias · 59f4c3b8»): cerrado.

## Documentación en Drive
[Agentes IA](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit), Historial: entradas del 21-dic (menciones) y del 22-dic (id en el título).
