# Prioridades de pendientes — agent-hz498 (proyecto `~/work`)

Índice por orden de prioridad de lo abierto en `.claude/pendientes.md`. Creado el 20-dic-2026, 04:07, por petición de Carlos («debería haber un índice de prioridades con punteros y, cuando tengas dudas, me pides que te diga el orden»). Chat «Listado de tareas pendientes · 322057bf», https://claude.ai/code/session_01RiKWLnC1Ed5UCLhzgm7pni, `claude --resume 322057bf-4783-501e-9443-c3ebf2704706`.

**Cómo se usa:**
- Cada punto dice el **problema y el objetivo en una o dos frases** (regla J del global) y lleva el puntero a su bloque, que es donde está el detalle. Aquí no se copia nada del bloque.
- **El orden lo decide Carlos.** Al añadir un punto o si dudo de dónde va, lo pongo al final de su grupo y le pregunto el puesto. No reordeno por mi cuenta.
- Antes de decir el estado de un punto, leo **entero** su bloque (sin recortar líneas) y su fichero de tarea si lo tiene. Lo cerrado sale de aquí.
- Las tareas `tg-*` que lleva otra sesión salen con su nombre; su estado lo da esa sesión.

Base: la lista [12] del 19-dic (chat «Forma de trabajar · 5f08a294»; Carlos, qn12: «orden sin cambios»), reordenada por Carlos el 20-dic, 04:0x.

## Arriba del todo (Carlos, 20-dic)
1. **PR: acceso de diagnóstico de Claude y baja de la CA antigua.**
   - Problema: Claude no puede entrar en PR (la web n.º 1) ni para leer logs. En una caída depende de que Carlos esté. Además, la CA antigua de fichero sigue firmando los certificados de lectura de 4 servidores, y Carlos quiere darla de baja «ya mismo».
   - Objetivo: dar de alta `agent-diag` en PR con Carlos delante (solo lectura con un script fijo; ya está probado en staging-hz499 el 18-dic). Después, volver a firmar los 4 `agent` con la CA del Mac, quitar la CA antigua de cada servidor y mirar si `macconian` sigue con sudo en PR.
   - Puntero: pendientes → «Niveles de acceso de Claude, acceso de diagnóstico a PR y Z4 Servers al día» → «Respuestas de Carlos a [1] (18-dic, 21:4x)».
2. **Lo que Carlos aprobó y no se hizo.**
   - Problema: hay 4 cosas con OK que nadie ha hecho y que no tenían bloque propio:
     - el snippet de nginx en la rama master de z4stack;
     - el vigía de soporte@ con «un asunto = una tarea»;
     - las huellas de llaves de iap-hz512;
     - la caducidad de los binlogs de iap-hz512.
   - Objetivo: hacerlas o volver a pedir el OK.
   - Puntero: pendientes → «Autorizar a Claude por Telegram con seguridad» → «19-dic, 04:03-04:19», punto (5).
3. **Limpieza y rotación de copias en Drive.**
   - Problema: la unidad «Backups webs» tiene ocupados 11 de 12 TB (dato de Carlos, 20-dic) y todavía no se rota nada. Además, hay webs activas sin copia reciente.
   - Objetivo: aplicar la regla de retención que ya está aprobada, para liberar espacio sin perder la última copia buena de cada web, y que toda web activa suba copia.
   - Puntero: pendientes → «Limpieza y rotación de copias en Drive, unidad «Backups webs»» → «Siguiente (sesión nueva, relevo del 19-dic 04:3x)».
4. **Migración de IAP a iap-hz512.**
   - Problema: IAP (la web n.º 2) sigue en el hosting compartido de Dinahosting, sin z4stack, sin copias propias y con pocos accesos de Claude. El servidor nuevo está listo y vacío desde el 14-dic.
   - Objetivo: terminar A.4/A.5 (puerto y accesos) y migrar la web, probando después el camino del lead.
   - Puntero: pendientes → «Migración de IAP a iap-hz512» → «Relevo (15-dic)».

## Con fecha (lo llevan sus sesiones; puestos 5 y 6 confirmados por Carlos el 20-dic)
5. **Alavela, subsanación para red.es: la entrega es el martes 22-dic.**
   - Problema: red.es pide el Excel de accesibilidad con resultados reales. Quedan las casillas del vídeo (falta el OK de Carlos a ponerle sonido con controles) y avisar a Nuria.
   - Objetivo: entregarle a Nuria el Excel listo el lunes 21.
   - La lleva `tg-alavelayachting-accesibilidad-20261217-1803`. Puntero: pendientes → «alavelayachting.com: subsanación de accesibilidad para red.es».
6. **Cuentas de Aida y Nuria: la fecha tope es el 24-dic.**
   - Problema: siguen con el SMS como segundo paso, y ahora sus cuentas dan órdenes a Claude.
   - Objetivo: passkeys y verificación en dos pasos de Telegram.
   - Puntero: pendientes → «Máximo de tareas `tg-*` y seguridad de las cuentas del equipo» (tema [id: 743]).

## Seguridad de webs VIP
7. **Avisos de Solid: montar el vigía.**
   - Problema: Solid avisa de plugins vulnerables a tech@, y nadie los mira. Desde el 20-dic, 04:15, los correos entrantes a tech@ ya llegan a z4agente@: Carlos creó la regla en «Routing»; antes solo estaba en «Compliance», que copiaba los salientes. Lo comprobé con su correo «test 2». Falta ver llegar un aviso real de Solid (escanea a las 11:25 y a las 23:25).
   - Objetivo: montar el vigía `z4-solid-vigia`, que ya tiene OK. Avisa por Telegram de las vulnerabilidades nuevas y pide OK para parchear.
   - Puntero: pendientes → «Avisos de Solid Security…» → «Diseño acordado (11-dic)» y «Siguiente paso».
8. **nginx 1.21.6 en z4studios.com.**
   - Problema: tiene fallos que DigitalOcean califica de críticos (CVSS 9.2). PR está sin mirar.
   - Objetivo: subir a 1.30.9 en una ventana que fije Carlos.
   - Puntero: pendientes → «Migración de IAP a iap-hz512» (punto de nginx).
9. **Fallo de nginx que deja descargar copias y logs.**
   - Problema: nginx no lee `.htaccess`, así que las copias y los logs dentro de la web se pueden descargar desde fuera. Solo está arreglado en z4studios-com-hz455 y staging-hz499.
   - Objetivo: llevar el snippet a iap-hz512, PR y los droplets de DigitalOcean (Dolibarr incluido).
   - Puntero: pendientes → «Limpieza y rotación de copias en Drive…» (tandas del snippet).
10. **Caídas dadas por buenas mirando la portada cacheada.**
    - Problema: el 18-dic se cerró una caída de IAP porque la portada respondía desde la caché de Cloudflare, cuando la web seguía caída. Además, Zerebro y Zentralita se pisan.
    - Objetivo: regla y script para comprobar una página sin caché y la URL del monitor antes de decir «funciona», y un reparto claro entre las dos.
    - Puntero: pendientes → «Caídas: nunca «funciona» sin probar una página sin caché…».
    - **Vía libre de Carlos (20-dic, 04:1x, qn2 punto 3: «OK»):** «regla y script de comprobación de caídas». **En marcha** en un chat nuevo, «Caídas sin caché - regla y script de comprobación», que abrió Carlos el 20-dic.

## Puntos únicos de fallo
11. **Todo Claude vive en agent-hz498, sin copia de los chats fuera.**
    - Problema: si cae ese servidor, se pierden las sesiones y los accesos.
    - Objetivo: copia a Drive y servidor de reserva agent-hz511. Esperan 6 respuestas de Carlos.
    - Puntero: pendientes → «Contingencia y mudanza a agent-hz511» → relevo del 10-dic. Los `agent-*` caducan el 5-ene (hay un aviso el 28-dic).

## Accesos, credenciales y caídas sin urgencia
12. **gestionarroba.com da 526 desde el 13-dic.**
    - Problema: el certificado del origen ha caducado.
    - Objetivo: renovarlo, o decidir que se queda caída hasta pasarla a estática (Carlos: «ya lo haremos»).
    - Puntero: pendientes → «Desde Telegram», 16-dic.
13. **staging-hz499: 25 ficheros con secretos legibles por otros y el uid 1002 huérfano.**
    - Problema: cualquier usuario del servidor puede leer 25 ficheros con secretos, entre ellos una llave SFTP de resources-hz458. Además, la carpeta de scripts que ejecuta root es de un uid sin dueño (1002), y lo heredaría cualquier usuario nuevo.
    - Objetivo: quitar el permiso de lectura (Carlos dio el OK el 8-dic).
    - Puntero: pendientes → «Plan y decisiones del alta» («uid 1002 huérfano en staging») y `staging-hz499/.claude/pendientes.md` (línea de «Seguridad»).
14. **Restos de Maka y de 2019.**
    - Problema:
      - llave del git y palabras de Akeeba;
      - una llave SFTP dentro del repo;
      - un token de GitHub en claro en z4studios-com-hz455;
      - el filtro de Cloudflare sin llevar a PR.
    - Objetivo: rotar y limpiar, con plan de dónde se usa cada cosa.
    - Puntero: pendientes → «Credenciales de z4stack que han estado a la vista».
15. **resources-hz458: SSH de 2016 abierto a internet.**
    - Problema: un SSH antiguo escucha abierto a todo internet en un servidor de producción. Es una puerta de entrada que no hace falta.
    - Objetivo: cerrarlo o limitarlo. Está aparcado con el firewall.
    - Puntero: pendientes → «Firewall de SSH con lista de IPs».

## Clientes o equipo esperando, sin urgencia
16. **ANKA: eliminar el hosting el 4-ene.**
    - Problema: el cliente acabó el 17-dic. La web está apagada y con copia en Drive, pero el hosting sigue existiendo.
    - Objetivo: eliminarlo el 4-ene, la fecha que eligió Nuria, con el OK final de Carlos, como dice la norma aprobada (Carlos retiró la duda el 20-dic: «olvídalo»).
    - La lleva `tg-anka-baja-hosting-20261217-1150`. Puntero: pendientes → «Baja del hosting de ANKA».
17. **Blog El Cerebro de Aparicio.**
    - Problema: un Joomla con PHP 5.6 en un servidor propio solo para él. Se cayó el 19-20 dic y vuelve a funcionar desde el 20-dic.
    - Objetivo: pasar lo importante al WordPress y eliminar pr-blogelcerebrodeaparicio-hz438.
    - Puntero: pendientes → «Blog El Cerebro de Aparicio…».
18. **Otros:**
    - landing de Agentes IA duplicada para Aida;
    - diazaparicio a estática (`pr-diazaparicio-hz441/.claude/pendientes.md`);
    - Lucas tiene que confirmar lo de clubagencias (pendientes → «Captcha y documento de clubagencias»).

## Mejoras internas y aparcados
Auditoría de `z4-firma` («ya te diré»); hook de encargos duplicados (lo instala Carlos); horas futuras en `z4-gdocs-entrada.py`; firewall SSH; navegador; correo de clientes; plataforma de hosting; Claude Code 2.1.352; GA4 de IAP; tareas en pausa; id en el título; limpieza del Cerebro de Zerebro (29-dic).

## Salido de la lista
- Sugerencias invisibles en Docs: cerrada el 20-dic, 03:5x.
- Renovación de los VPS de OVH y del Cloud de SiteGround: se renuevan solos (Carlos, 20-dic).
- iap.z4st.com: se deja caer el 24-dic (qn12).
- Control del gasto en subagentes: cerrado el 20-dic, 02:47.
