# Tarea: pasar las webs del Cloud 2 de SiteGround al Cloud 1 y cancelar el 2
Chat: «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34» — https://claude.ai/code/session_01RiKWLo3Bhc24RzhDEugexb — id local `b7894b34-f45c-54e1-8360-a54d11b91ebf`. Creado el 27-dic-2026. Detalle: primer bloque de `pendientes.md`; cobros en `hechos.md`.
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar.

## Objetivo
Cloud 2 (`c1102582.sgvps.net`, 34.175.84.82) vacío y cancelado **antes del cobro del 23-ene-2027**. Se queda el Cloud 1 (`c121554.sgvps.net`, 34.175.236.67): 148 €/mes sin IVA (179,08 con IVA); ahorro 112 €/mes sin IVA.

## Alcance
- Se mueven, por orden: equipate77.com, clubagencias.com, muriblat.com (es la web REAL; en el panel salía como «muriblat.z4st.com»: NO borrar).
- Las últimas, según lo que digan Nuria, Aida y el cliente: yesosrubio.com y yesosrubio.myz4.com (moverlas, o solo copia en Drive).
- No se tocan, se van al cancelar el Cloud 2 (Carlos, 29-dic): alavelayachting.z4st.com, alavelayachting.es, nuriad23, 24, 25, 26 y 28 (esta, con el instalador abierto; le da igual).
- Corner Salud: fuera; lo dirá Carlos, no preguntar.

## Aprobado por Carlos
- 27-dic, ~20:0x: pasar ya las webs del 2 al 1 y dejar de pagar el 2; equipate77 «Muevela, no quiero perder dinero»; las nuriad «Son basura».
- 27-dic, 20:2x (a la lista [2]): (1) aviso de calendario: «No hace falta, lo haremos cuando esté todo hecho, con calma y sensatez» → sin aviso. (2) borrar: «Esperamos a confirmar lo de Alavela. No hace falta ninguna copia al drive.» → **no borrar nada todavía**; cuando se borre, sin copia en Drive. (3) preguntar a Nuria por Yesos Rubio: «Sí, hazlo»; cree que es un tema raro por el Kit Digital (la web se movió a nuestro servidor hasta cobrar el kit; al cobrarlo, a su servidor y fuera) y pide revisar antes el [historial de Yesos Rubio](https://docs.google.com/document/d/1PQxdpooRMXxxy3ZDrWOTh26rbugXy29_WRPmaDgv3_0/edit?tab=t.0#heading=h.aobhd8eth63i).
- 27-dic, ~20:5x (a la lista [4]): (1) mover también yesosrubio.com y el cubicaje al Cloud 1, salvo que Nuria diga otra cosa: «Sí». (2) capturas de correo pasadas: **alavelayachting.es, sin cuentas**; **equipate77.com, 3 cuentas: info@ (33 MB), test-odoo@ y no-reply@ (0 MB)**; pedidos@ no es una cuenta.
- 27-dic, ~21:1x (a la lista [6]): (1) sobre preguntar a SiteGround, literal: «Has buscado en nuestra docu? creo que eso ya está documentado y Maka ya hizo un protocolo para migrar o mover sitios de SG, no? como lo suele hacer Maka? lo ideal es hacerlo como lo hace él» → **no preguntar a SiteGround hasta buscarlo; hacerlo como Maka**. (2) capturas de los dos Clouds pasadas; «dejalo documentado en el historial nuevo de SG». (3) plan: «OK, pero ten en cuenta que clubagencias es sagrada, ya que es de PR, y Pedro y Lucas están entrando de vez en cuando. […] si se cae 1h no es un problema porque no está activa aún, pero debe hacerse bien».
- **Capturas (27-dic; `~/work/agent-hz498/20261227-cloud2/capturas/` 4, 5 y 6.webp):** Cloud 2 (4 CPU, 8 GB, 120 GB; expira 28-ene-2027), último mes: CPU casi 0, pico 0,3 núcleos; RAM real 0,7-2,5 GB; CPU por web, en su captura (casi todo, equipate77). Cloud 1 (4 CPU, 9 GB, 190 GB; expira 9-ene-2027): RAM real 1,4-6,6; CPU al día subiendo; doncopion 69.952, cornersalud 52.533; 47,08 GB libres. artesaniaarabar.es, 9,9 GB de 9,77 de su cuota (en rojo). SiteGround «Migrar sitios web»: plugin gratis, o a mano por su equipo a 30 € + IVA por sitio, sin dominio ni correo.
- **27-dic, 21:3x (a la lista [7]):** (1) aviso automático «preguntar a un proveedor»: «OK» (prepararlo y enseñarle el código antes de instalar). (2) «OK, pero añade una skill con ste tipo de migracion deneo de la skill que tengas de migracion generica. Y revisa si este protocolo es el más adecuado. Porque para Maka que es humano quiza es el mejor, pero debes pensar si para ti es igual de eficiente o si crees que puedes mejorarlo. Lo que veas.»
- Alavela: confirmar al 100 % cuál es su web y cuál la nuestra, por qué el .es está en SiteGround, si el .es está activo y si el kit está cobrado; hay conflicto con el cliente. Fuentes que dio: [documento](https://docs.google.com/document/d/1b4ny6tIYhmOkMmT35ZDgzY_jeTyMzzKbuNtCvGMdq6E/edit?tab=t.0) y el correo final en PDF (`~/.claude/uploads/b7894b34-…/bd1eddee-Correo_de_Z4…pdf`; «no hay más emails ni comunicaciones después»).

## Hecho
- 27-dic, 20:29: preguntas a Nuria y Aida, tema 1454 (`/srv/z4-bandeja/20261227-2029-siteground-alavela-yesos.md`).
- 27-dic, 20:30: visto qué sirve el Cloud 2 para sus 12 sitios (petición directa a 34.175.84.82): equipate77, clubagencias («Web en mantenimiento»), muriblat y yesosrubio.com, la web real; yesosrubio.myz4.com y alavelayachting.z4st.com, mantenimiento; alavelayachting.es, WordPress vacío («My WordPress», creado el 20-abr-2026, 11:53); nuriad23 «Plugins», 24 Dolibarr, 25 en construcción, 26 vhost por defecto, 28 sin título.
- Sin acceso: ficha comercial de Nikolay (1nuElYuV…), subsanación (1Wxzixc-…), pago de la Fase I (13c9ZLGY…) y los tres del kit de Yesos (18ikvbr2…, 15H7_L2V…, 1TR3yZF3…).

- 27-dic, 20:41-20:46: **inventario por dentro, solo lectura**. Salidas en `~/work/agent-hz498/20261227-cloud2/`; resumen en las 6 fichas de `~/work/fichas/.claude/`.
  - **Tamaño real a mover:** equipate77 9,2 GB + 0,95 de BD; clubagencias 1,3 + 0,66; muriblat 0,85 + 0,13; si se añaden, yesosrubio.com 0,98 + 0,18 y cubicaje 0,68 + 0,02. Sin contar buzones. Cloud 1: 47 GB libres de 183 (75 %). El resto de cada cuenta son copias de UpdraftPlus apartadas el 16-dic (clubagencias 6,8 GB, equipate77 1, muriblat 0,3, yesos 2,6, staging de Alavela 2,1).
  - **Yesos Rubio:** la web se usa (visitas y formularios hasta el 26-dic); el cubicaje, nunca (0 pedidos, rutas y vehículos).
  - **Alavela:** el staging no tiene nada posterior a la copia del 14-jul; la .com, más nueva.
  - **clubagencias:** el usuario «Pedro» entró el 22-dic-2026. DNS: equipate77 y clubagencias en Cloudflare; muriblat en ns1/ns2.siteground.net.

- 27-dic, 21:22-21:26: **encontrado cómo lo hace Maka** (dominio temporal + UpdraftPlus; y su nota del 30-may-2025 sobre el soporte de SG) y plan rehecho. Entrada en el [historial de SiteGround](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit) (sugerencia, 27-dic), sin capturas: el modo automático bloqueó hacerlas públicas. Subidas y privadas en la Mi unidad de agent-claudina: Cloud 2 `1-34WaPHbKCpmftx1pevbufc2xW8IMY9D` (1269×2000), Cloud 1 `1DG31e-bvbry7QMZIoraVzQU79yOE8Nk8` (1225×2000); en la entrada pone «Capturas: pendientes de insertar aquí». Después, a la papelera.
- 27-dic, 21:35: **método revisado: esqueleto de Maka (dominio temporal, probar, cambiar dominio, original intacto) y copia por SSH en vez de UpdraftPlus** (UpdraftPlus, reserva). Skill: `~/.claude/skills/z4-migracion-web/siteground.md`. (Dudas del dominio y los buzones, ahí.)
- 28-dic, 01:04: Carlos aprueba (chat a39f6ebf) el freno por carga en equipate77 y yesosrubio.com al moverlas; en Yesos, con Cloudflare y sin mu-plugin (01:3x). Detalle en el plan. Yesos está en la cuenta de Cloudflare `tech@` (Carlos, 29-dic).

- **28-dic, 14:05, Nuria (tema 1454):** Yesos Rubio ya no es cliente; el kit está hecho y cobrado entero; por el cubicaje no pagan ni le consta que deban; nadie sabía que el hosting es nuestro (solo está en el documento de Maka) y no hay tarea para pedir renovación. Lo llevó Aida. **Alavela (Nuria, 14:15):** subsanación entregada el 21; fase I cobrada en Presencia Avanzada y Gestión de Procesos, Sitio Web en revisión; faltan las 3 justificaciones de la fase II (tope, 17-feb-2027); red.es revisa la .com; no necesita la copia de pruebas; del .es vacío, no sabe quién lo creó y supone que se puede borrar. Aida, sin contestar.

- **29-dic, 13:3x, Carlos (a la lista [13]):** Yesos: «Hay que hacer algo. Explicaselo muy bien a Nuria y a Aida y abre tarea […] la dejamos para la última y dependiendo lo que digan Nuria y Aida, y el cliente, decidimos si migrarla o quedarnos solo con una copia en drive y listo (de ambas webs)». Ensayo: «No [con el cubicaje] […] hagamoslo con otra web que sepamos que hay que migrar, como E77 u otra que veas mejor». Tarea enviada a las 13:33: tema 1491, `/srv/z4-bandeja/20261229-1333-yesosrubio-hosting.md`.

## Siguiente paso exacto
1. Ensayo con **equipate77** (de Z4, sin cliente; tiene buzones). Sitio nuevo hecho (29-dic, 14:04): `nuriad29.sg-host.com`, alias `equipate77-nuevo-hz508`, PHP 8.2.37, con la CA puesta. Certificado `web-equipate77` puesto y probado en los dos sitios, hasta el 30-dic a las 04:07. **Copia completa lanzada el 29-dic, 17:50** (Carlos: «Lanzalo ya»; servicio de usuario `z4-copia-equipate77-20261230`, temporizador quitado). **Al acabar:** leer `RESULTADO` en `~/work/agent-hz498/20261229-equipate77-nuevo/salida-todo-*/` y `NOTAS.md`; si va bien, revisar la web nueva y medir la RAM. A la skill (con OK): volcar siempre con `utf8mb4`.
2. Respuestas de Nuria y Aida en el tema 1491 (fin de los 12 meses del kit, quién habla con el cliente, precios).
3. De uno en uno: freno de bots de equipate77, contraseñas a la vista (Migraciones web y EMAILS) y hacer públicas un momento las dos capturas.
4. Al final: historial de cada web y Z4 Servers; cancelar el Cloud 2, con OK aparte.

## Espera a Carlos
- Nada bloqueante (firma recibida, 29-dic, 14:07; último «Qué necesito de ti»: [17]). RAM: se decide tras la copia, avisa Carlos.
