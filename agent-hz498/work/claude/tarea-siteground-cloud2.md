# Tarea: pasar las webs del Cloud 2 de SiteGround al Cloud 1 y cancelar el 2
Chat: «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34» — https://claude.ai/code/session_01RiKWLo3Bhc24RzhDEugexb — id local `b7894b34-f45c-54e1-8360-a54d11b91ebf`. Creado el 27-dic-2026. Detalle: primer bloque de `pendientes.md`; cobros en `hechos.md`.

## Objetivo
Cloud 2 (`c1102582.sgvps.net`, 34.175.84.82) vacío y cancelado **antes del cobro del 23-ene-2027**. Se queda el Cloud 1 (`c121554.sgvps.net`, 34.175.236.67): 148 €/mes sin IVA (179,08 con IVA); ahorro 112 €/mes sin IVA.

## Alcance
- Se mueven, por orden: equipate77.com, clubagencias.com, muriblat.com (es la web REAL; en el panel salía como «muriblat.z4st.com»: NO borrar).
- Por preguntar a Nuria: yesosrubio.com y yesosrubio.myz4.com.
- Candidatas a borrar (7): alavelayachting.z4st.com, alavelayachting.es, nuriad23, 24, 25, 26 y 28.
- Corner Salud: fuera; lo dirá Carlos, no preguntar.

## Aprobado por Carlos
- 27-dic, ~20:0x: pasar ya las webs del 2 al 1 y dejar de pagar el 2; equipate77 «Muevela, no quiero perder dinero»; las nuriad «Son basura».
- 27-dic, 20:2x (a la lista [2]): (1) aviso de calendario: «No hace falta, lo haremos cuando esté todo hecho, con calma y sensatez» → sin aviso. (2) borrar: «Esperamos a confirmar lo de Alavela. No hace falta ninguna copia al drive.» → **no borrar nada todavía**; cuando se borre, sin copia en Drive. (3) preguntar a Nuria por Yesos Rubio: «Sí, hazlo»; cree que es un tema raro por el Kit Digital (la web se movió a nuestro servidor hasta cobrar el kit; al cobrarlo, a su servidor y fuera) y pide revisar antes el [historial de Yesos Rubio](https://docs.google.com/document/d/1PQxdpooRMXxxy3ZDrWOTh26rbugXy29_WRPmaDgv3_0/edit?tab=t.0#heading=h.aobhd8eth63i). (4) firma: sin contestar.
- 27-dic, ~20:5x (a la lista [4]): (1) mover también yesosrubio.com y el cubicaje al Cloud 1, salvo que Nuria diga otra cosa: «Sí». (2) capturas de correo pasadas: **alavelayachting.es, sin cuentas**; **equipate77.com, 3 cuentas: info@ (33 MB), test-odoo@ y no-reply@ (0 MB)**; pedidos@ no es una cuenta.
- Alavela: confirmar al 100 % cuál es su web y cuál la nuestra, por qué el .es está en SiteGround, si el .es está activo y si el kit está cobrado; hay conflicto con el cliente. Revisar historial, correos y preguntar a Aida y Nuria. Fuentes que dio: [documento](https://docs.google.com/document/d/1b4ny6tIYhmOkMmT35ZDgzY_jeTyMzzKbuNtCvGMdq6E/edit?tab=t.0) y el correo final en PDF (`~/.claude/uploads/b7894b34-…/bd1eddee-Correo_de_Z4…pdf`; «no hay más emails ni comunicaciones después»).

## Hecho
- Listado, tarifas, facturas y ahorro (solo lectura). Nada cambiado en servidores ni en Drive.
- 27-dic, 20:29: preguntas a Nuria y Aida en Telegram, tema 1454 (`/srv/z4-bandeja/20261227-2029-siteground-alavela-yesos.md`, respuesta-1). Las respuestas llegan a este chat.
- 27-dic, 20:30: visto qué sirve el Cloud 2 para sus 12 sitios (petición directa a 34.175.84.82): equipate77, clubagencias («Web en mantenimiento»), muriblat y yesosrubio.com, la web real; yesosrubio.myz4.com y alavelayachting.z4st.com, mantenimiento; alavelayachting.es, WordPress vacío («My WordPress», creado el 20-abr-2026, 11:53); nuriad23 «Plugins», 24 Dolibarr, 25 en construcción, 26 vhost por defecto, 28 sin título.
- Leídos: PDF de Alavela entero; de los historiales de Alavela y Yesos Rubio, los apartados de dominio, hosting, kit y las entradas de 2026 (no enteros); entero, «Presencia Avanzada» de Alavela. Sin acceso: ficha comercial de Nikolay (1nuElYuV…), subsanación (1Wxzixc-…), pago de la Fase I (13c9ZLGY…) y los tres del kit de Yesos (18ikvbr2…, 15H7_L2V…, 1TR3yZF3…).

- 27-dic, 20:41-20:46: **inventario por dentro, solo lectura** (certificado `web-sg-todas` de 20:38 a 21:09; Carlos: «entres en todas las webs que necesites»). Salidas en `~/work/agent-hz498/20261227-cloud2/`; resumen en las 6 fichas de `~/work/fichas/.claude/`.
  - **Tamaño real a mover:** equipate77 9,2 GB + 0,95 de BD; clubagencias 1,3 + 0,66; muriblat 0,85 + 0,13; si se añaden, yesosrubio.com 0,98 + 0,18 y cubicaje 0,68 + 0,02. Sin contar buzones. Cloud 1: 47 GB libres de 183 (75 %). El resto de cada cuenta son copias de UpdraftPlus apartadas el 16-dic (clubagencias 6,8 GB, equipate77 1, muriblat 0,3, yesos 2,6, staging de Alavela 2,1).
  - **Yesos Rubio:** la web se usa (visitas y formularios hasta el 26-dic); el cubicaje, nunca (0 pedidos, rutas y vehículos).
  - **Alavela:** el staging no tiene nada posterior a la copia del 14-jul; la .com, más nueva.
  - **clubagencias:** el usuario «Pedro» entró el 22-dic-2026. DNS: equipate77 y clubagencias en Cloudflare; muriblat en ns1/ns2.siteground.net.

- 27-dic, 21:00-21:02: leídos los apartados de Migraciones web que tocan SiteGround; plan escrito en `plan-siteground-cloud2.md` (PROPUESTA). Peticiones por día en `~/work/agent-hz498/20261227-cloud2/carga-*.txt`.

## Siguiente paso exacto
1. Respuesta de SiteGround (la pregunta Carlos): si es la vía A, rehacer el plan con ella; si no, vía B, empezando por el cubicaje como ensayo.
2. Memoria del Cloud 2 (captura) antes de mover nada; la del Cloud 1 ya consta (5,5 GB de 9 en uso normal, 24-dic).
3. Respuestas de Nuria y Aida (tema 1454): Alavela y Yesos Rubio.
4. Al final: documentar en el [historial de SiteGround](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit) y en el de cada web; Z4 Servers; borrar lo aprobado; quitar la renovación del Cloud 2.

## Espera a Carlos
- Lista [6], 27-dic (sustituye a la [5]): (1) enviar el texto al soporte de SiteGround; (2) captura del uso de memoria del Cloud 2; (3) OK al orden, a la fecha (movidas hacia el 8-ene) y a los cuatro cambios; (4) freno de bots en equipate77 y yesosrubio.com al moverlas.
