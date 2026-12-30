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

- **30-dic, 03:08 (chat b7894b34, a raíz de una pregunta de Carlos): usar la hoja Inventario de protocolos y skills entera, no solo «Léeme».** Su pestaña «Apartados» (copia local: `~/work/agent-hz498/20261224-protocolos/apartados.csv`, columna «Apartado») tiene 143 títulos sobre migraciones en 27 documentos; el primer mensaje solo nombraba unos pocos. Faltaban, como candidatos: Protocolo Ciclo de vida web («Migración web y/o cambio de dominio», «Migración de email»), Servicios paquetizados («Precios de migraciones sueltas y protocolos de ejecución del trabajo»), WEB & WORDPRESS. Manual para dummies («Migración de servidor y/o Cambio de Dominio»), Servidores & Cloud Computing («Nuestro DigitalOcean + Migraciones a Siteground»), PRESTASHOP, JOOMLA!, Backups («migración de urgencia con UpdraftPlus») y Docker. Búsqueda por título, del 24-dic: orienta, no es completa, y 69 documentos sin acceso no están.
- **Obligatorio al crear el protocolo (Carlos, 30-dic, 03:15, literal: «cuando crees el nuevo protocolo actualiza ese sheet»):** actualizar la hoja Inventario de protocolos y skills en el mismo paso que el enlace del Índice General. Pestaña «Índice», su fila con tipo, skill y enlace; pestaña «Apartados», sus títulos; «Léeme», recuentos y fecha. La tarea no se cierra sin esto.

- **30-dic, 03:47 (chat b7894b34, equipate77): falta un paso para el correo que ENVÍA la web.** WP Mail SMTP envía por `c1102582.sgvps.net:465`, el servidor viejo, con el buzón no-reply@ y su clave. Si no se cambia, la web deja de enviar al cerrar el hosting viejo, no el día del corte: nadie lo nota hasta dos semanas después. Hace falta crear ese buzón en el destino y poner en el plugin el servidor y la clave nuevos (F1, 4.7 y F6). Aunque Carlos diga que no se mueven los mensajes, el buzón que envía sí hace falta. Mirarlo también en muriblat.
- **30-dic, 03:47 (mismo chat): antes del corte, mirar señales de intrusión en el original** (administradores, PHP en uploads, `wp core/plugin verify-checksums`, registros), sobre todo si Solid avisa de un fallo explotable. No se lleva una web tocada a un Cloud con otras webs.

### Fase 1 hecha (30-dic-2026, 03:13; chat «Protocolo de migraciones - Diseño», https://claude.ai/code/session_01RiKWLo3kBZa3b7zaSXGwBA, `claude --resume 954dead2-015d-4883-a456-3f3241df2cd1`)
- Propuesta en `~/work/agent-hz498/20261229-protocolo-migraciones/propuesta-fase1.md` y en la respuesta [1] del chat; espera a Carlos. Los tres hallazgos de arriba están recogidos (pasos 0.4, 2.1, 4.0 y 4.7 del camino 1; el inventario, en «Para la fase 2»).
- **Tipos de migración que salen de la lectura:** entre SiteGround (ahora: equipate77, muriblat, clubagencias y quizá Yesos Rubio); a z4stack (IAP hecha; vienen Corner Salud y doncopion.es); a SiteGround desde fuera (2023-2024, no viene ninguna); solo con el panel de WordPress; y salidas (al hosting del cliente, 90 € en Servicios paquetizados; Alavela y quizá Yesos Rubio).
- **Otros documentos apuntan a anclas de Migraciones web:** Ciclo de vida web (`h.jrx1uw83q4d3` y `h.ywy1gl516obf`, esta sin localizar), WEB & WORDPRESS, Backups, Servidores & Cloud (`h.u6dpn96psi2a`). No se mueve nada de ese documento.
- **Contradicciones nuevas, además de las que ya estaban:** EMAILS titula «Migración con thunderbird (recomendado 2023…)» y dentro dice «NO FIABLE»; MySQL da `wp db export` por «NO RECOMENDADO» y es lo que se usó en equipate77; z4stack dice «No hace falta generar certs» y su nota del 17-dic avisa de que caducan.

- **30-dic, 03:19, repaso con `z4-cerebro-donde.py` (no cambia la propuesta, la completa):** (1) `wp db export` en SiteGround ya se usó con OK de Carlos (plan de Holaducha, 14-dic) y en z4stack falla por TLS sin `--skip-ssl-verify-server-cert` (hechos de z4studios-com-hz455): en z4stack, `mysqldump`. (2) El camino 2 no corre prisa: antes de mover doncopion.es y Corner Salud va «llevar un cambio de z4stack a todos los servidores» (OK del 22-dic) y sigue por decidir dónde va cada tipo de web (`pendientes-plataforma-de-hosting-para-todas-las-webs.md`); el protocolo empieza con el destino ya decidido y enlaza esa decisión. (3) El texto de los documentos se leyó por exportación; el permiso se comprobó con `read_doc`. En WEB & WORDPRESS, 4 de los 6 apartados que lista el inventario; sin leer «Migración de contenido» y «Cambiar dominio del sitio web».

### Fase 2: protocolo creado (30-dic-2026, 03:36; mismo chat, 954dead2)
- **[Protocolo de migración de webs](https://docs.google.com/document/d/1Bo5gOtsx87HFUmUby-6q_NipNL1-WpW4rGPE-AXEZa8/edit)**, enlazado en el Índice General (sugerencia). Detalle en `tarea-protocolo-migraciones.md`.
- **Para el chat b7894b34 (equipate77):** el corte se hace con el camino 1. Antes de los buzones de equipate77 y de muriblat, preguntar a Carlos: puede que no haga falta migrarlos (30-dic). Los pasos 1.4, 1.5, 4.3, 4.4 y 4.5 están sin ensayar: apuntar en «Hallazgos de otros chats» lo que salga distinto. Las contraseñas a la vista las ha llevado este chat (sugerencia puesta en los dos documentos).
- [ ] Línea del protocolo en la skill `z4-migracion-web` (espera OK de Carlos al diff).
- [ ] Prueba del minuto con Nuria y Aida.
- [ ] Guion de copia tras el corte de equipate77, con muriblat de primera prueba (OK de Carlos, 30-dic).
- [ ] Recorte de la skill tras el corte de equipate77 (OK de Carlos, 30-dic; con diff).
- [ ] Camino 2 (a z4stack), antes de Corner Salud y doncopion.es.

### Primer mensaje del chat
Ver `~/work/agent-hz498/20261229-protocolo-migraciones/primer-mensaje.md`.
