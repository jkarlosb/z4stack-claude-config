---
name: z4-web-nueva
description: Crear una web nueva para un cliente de Z4 desde cero (corporativa, tienda online o Kit Digital) - del primer pago a la entrega, dominio, hosting o servidor con z4stack, primer acceso a WordPress, copias, monitor, pruebas y entrega - qué apartado del protocolo de Drive toca en cada fase, qué necesita OK de Carlos y qué órdenes borran datos. Úsala siempre que se hable de crear, montar o publicar una web nueva, de registrar un dominio o contratar un hosting para ella, o de ejecutar el deploy de z4stack, antes del primer paso, y al retomar una a medias.
---

# Crear una web nueva
**Los pasos viven en Drive: [Ciclo de vida web](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit). Se lee entero el apartado de la fase que toque, con sus enlaces, antes del plan:**
1. [Preparar proyecto](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.gk9ls7fr5re): no se empieza hasta que Producto o Contabilidad confirmen el primer pago. Kit Digital tiene su propio protocolo, enlazado ahí.
2. [Dominios, Hosting y DNS](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.41gd58qd1fg9) y, si lleva correo, [Cuentas de Email](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.bpch26928mo9).
3. [Montar servidor y stack](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.qmwm6ci3xrm3). En z4stack, además, [Opción 2 del deployment](https://docs.google.com/document/d/1zjYVqCUAz22FmiwzTeQGCyF6rxnRgGojYRnCgbSCmUs/edit#heading=h.mb91lon1vt0b) y la skill `z4-servidor-nuevo`.
4. [Primer acceso a WordPress](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.m15h65s1z6d4), [configuración genérica](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.9niolkn1cvu6), [copias](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.r2gohgl9wh41) y [funcionalidades](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.wnhzmy7vrrra) (tienda, idiomas, formularios).
5. [Antes de poner la web online](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.eclfrwgclrct) y [dar acceso al cliente](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit#heading=h.38lhoxuvyon0).

Si la web ya existe y se trae de otro sitio: `z4-migracion-web`. Si es una copia de prueba: `z4-staging`.

**Con OK de Carlos antes:** registrar un dominio, contratar un hosting o un servidor (es dinero), y elegir dónde va la web. Antes, mirar si hay un hosting libre que se pueda reutilizar.

**El deploy de z4stack puede borrar una web entera.** `--delete-data` elimina `data` y `httpdocs`, y con `--prod` también `certs`. Antes de lanzarlo, o de repetirlo: comprobar en qué servidor estoy y que no hay ninguna web dentro. Las pruebas, con `--debug`: repetir `--prod` puede hacer que Let's Encrypt bloquee el dominio.

**Lo que el protocolo dice dos veces, vale lo último:** el dominio, en OVH salvo duda clara (2025); el monitor de Site24x7, siempre, aunque no haya mantenimiento; Solid Security en vez de iThemes; Dinahosting ya no se usa.

**Lo que se olvida:**
- Renovación automática del dominio y documento de «Servicios contratados» (skill `z4-servicios-contratados`).
- Avisos de Solid, UpdraftPlus y WordPress: que no le lleguen al cliente.
- Probar el camino del lead: formulario, correo recibido, captcha y medición.
- El cliente no tiene usuario administrador salvo que lo pida Operaciones, y las contraseñas nunca van escritas en un correo.
- Alta de la web en Z4 Servers, su prioridad y su monitor (skill `z4-webs-prioridad`), y su historial y su ficha.

**Al cliente:** textos con `z4-respuestas-clientes`; los envía el equipo.
