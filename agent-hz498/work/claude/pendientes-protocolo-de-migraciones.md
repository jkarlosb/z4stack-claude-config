## Protocolo de migraciones que se entienda y se siga (Carlos, 29-dic-2026, 21:2x)
Sesión de origen: «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34», https://claude.ai/code/session_01RiKWLo3Bhc24RzhDEugexb, `claude --resume b7894b34-f45c-54e1-8360-a54d11b91ebf`. Fichero de tarea: `tarea-protocolo-migraciones.md`.
- **Problema:** Migraciones web (unos 183.000 caracteres) mezcla épocas, métodos y proveedores; hay dos vías que se contradicen y lo aprendido en las últimas migraciones está en notas sueltas y en la skill.
- **Objetivo:** un protocolo claro, con un tronco común y un camino por tipo de migración, enlazado desde el Índice General.

### Lo que se sabe
- **Contradicción:** «Migración pasando por un dominio temporal [Mejor procedimiento]» (Maka, 13-mar-2023, #heading=h.3t3vssk0jh75) dice restaurar todo menos `wp-config.php`; «Mover una web de un server a otro (migración) con acceso SSH» (Yago, #heading=h.iy7n0eny7act) lo copia entero. Resuelta por Carlos el 29-dic: entero.
- **Emoticonos:** volcado e importación con `utf8mb4`; sin eso se perdían 18 en equipate77. Nota puesta en MySQL → «Exportar base de datos (dump)» y en Migraciones web.
- **Migraciones hechas con sus notas:** IAP a z4stack (22-dic), en el documento de iap-hz512, «Qué se ha hecho distinto del protocolo» (14BUy7s-da1uiTXetAY1Ij_fTndtd8YYmvxYl7L0JQkw, #heading=h.p7hjbo63wqhg); equipate77 de SiteGround a SiteGround (29-dic, sin corte todavía), en el historial de SiteGround (17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI) y en `~/work/agent-hz498/20261229-equipate77-nuevo/NOTAS.md`.
- **Migraciones que vienen:** equipate77 (corte), muriblat, clubagencias, Corner Salud (VIP) y doncopion.es. Son dos caminos: SiteGround a SiteGround y SiteGround a z4stack.
- **Otros documentos:** z4stack → «[Proto] Cómo hacer el deployment de z4stack»; Protocolo de alta de servidores; MySQL; EMAILS (buzones); IONOS a SG (16e7XLmVThKSPppYMgicPHvZJKwFZ30kr_8uOfQ9XYTI); skill `z4-staging`; hoja Inventario de protocolos y skills (1bzPEOU0bIadUcsjL8OA6Kz9I-fV2lH68G4QsWJfcxKs).
- **En el Índice General**, «Migraciones» → «Migración de sitio web» apunta a Migraciones web, #heading=h.r7yeayp04v8b.
- **Ojo:** hay contraseñas a la vista en Migraciones web («Migración a dinahosting») y en EMAILS («Migración con imapsync»): no mostrarlas ni copiarlas.

### Hallazgos de otros chats (se añaden aquí; el chat del protocolo los recoge)
- **30-dic, 03:0x (chat b7894b34, equipate77):** ManageWP entra en la web cada noche hacia las 03:02 y crea y borra ficheros durante un minuto (`cloner.php`, `mwp_db/`). Ni la última copia ni el corte deben coincidir con esa hora, y tras el corte hay que comprobar que ManageWP vuelve a conectar con el sitio nuevo.
- **30-dic, 03:0x (mismo chat):** antes de la última copia, medir qué ha cambiado desde la primera (contenido, pedidos y ficheros): dice cuánto durará el corte. En equipate77, en 9 h: 0 contenidos, 0 pedidos y 59 ficheros (registros y dos reescritos iguales).

### Primer mensaje del chat
Ver `~/work/agent-hz498/20261229-protocolo-migraciones/primer-mensaje.md`.
