# Tarea: doncopion.es - que un cliente pueda comprar siempre, y qué hacer con el bot que coincidió con la caída del 21-dic
Chat: «doncopion compra y bot - que un cliente compre bien y qué solución aplicar», https://claude.ai/code/session_01RiKWLmvjiaTJQyVemeR5eu, `claude --resume 9b42a8b9-8c46-571a-a36d-6d8d7086dd0d` (desde el 22-dic-2026, 14:37). Chat anterior: tg-caida-corner-salud-20261221-1703, https://claude.ai/code/session_01RiKWLnzVU6jLy5TyEPtEnZ, `claude --resume 0be2b5be-48d0-4184-aa5b-4f4330a0002a`. Actualizado: 23-dic-2026, 17:17. Último «Qué necesito de ti» del chat anterior: [9].

## Objetivo (Carlos, 22-dic, relevo)
Literal: «Lo que quiero es que me expliques POR QUÉ decides aplicar esa solución y no otra. No me convence para nada todo lo que has hecho, demasiados errores y decisiones equivocadas que no me convencen, porque no las explicas bien y sobre todo me hace dudar que Doncopion funcione perfecto para un cliente humano que es lo principal».
1. **Lo principal: que un cliente humano compre sin problemas en doncopion.es**, hoy y con cualquier medida puesta.
2. Explicar qué solución y por qué esa y no otra, con todas las opciones delante.

## Decisiones y estado
- **La regla de Cloudflare propuesta (bloquear `cart/add-item` y `batch` + AS200373) está RETIRADA.** Carlos no puso ninguna regla (22-dic): «era una idea absurda que perdía de vista lo fundamental».
- **Carlos, 22-dic:** NO arreglar los cojines («son sus productos… No estamos aqui para trabajar gratis»; solo registrarlos para proponérselo). Compra de prueba: SIN OK todavía, antes «reflexionar despacio»: doncopion debe estar detrás de Sucuri y Cloudflare y que nadie entre por fuera. OK al aviso del certificado y a corregir el Doc: hechos.
- Nada cambiado en servidores ni webs. Todo fue lectura.
- Carlos, 14:04: un bloqueo a medida de un bot es un parche. 14:17: seguir por la app, sin escribir en URGENCIAS.
- Migrar Corner Salud: otra tarea, `20261222-1411-corner-salud-migracion`. No tocarla desde aquí.

## Comprobado por el chat nuevo (22-dic, 14:37-14:48; `~/work/agent-hz498/20261222-doncopion-compra/`; solo lectura, nada llegó a añadirse)
- **Cómo añade un cliente:** botón normal = formulario clásico (POST a la propia ficha), no la API de tienda. Visto en navegador con el calendario de sobremesa (escritorio), cortando la petición. Página de pago: clásica (shortcode), no bloques. Carrito y pago con producto dentro: SIN probar.
- **Google Pay, Apple Pay y Link (Stripe) sí usan la API de tienda:** `cart/add-item` si el cliente está identificado y el producto es simple (los de variaciones, `wc-ajax`), y `checkout` siempre. Sin identificar, el botón pide entrar o crear cuenta. Sale del código `express-checkout.js`; no pagado de verdad. **Bloquear `cart/add-item` rompía esa compra.**
- **Campo «solo letras» mal puesto (no tocar; registrado en pendientes):** 8 productos: 6070, 11267, 15931, 15933, 16416, 16486 (probado: rechaza su propio texto), 17291 y 17320.
- **El hosting (34.175.236.67) responde directo, sin Cloudflare ni Sucuri** (GET 200). Maka lo cerró en `.htaccess` en 2023; en `.htaccess_2` (4-dic-2025) ya está comentado y el actual no lo tiene. No se sabe quién ni cuándo.
- **DESMENTIDO: el bot NO entró directo.** Sus 1.058 peticiones (21 y 22-dic) llevan la huella JA4 de Sucuri: pasó por Cloudflare y Sucuri, sin referrer y sin que Sucuri lo parara (no sé por qué). Cerrar la entrada no lo habría parado. En 30 días, 446.807 líneas: 443.769 con esa huella, 18 con otra (12 purgas locales y 6 nuestras) y 3.020 sin huella (HTTP; 833 del propio servidor).
- **Riesgo al cerrarla:** el registro ve la IP real del visitante en ~95 % de las líneas: repetir la lista de 2023 en `.htaccess` podría dejar fuera a los clientes (deducido). Pedirlo a SiteGround por la IP que conecta (Doc Sucuri → «Filtrar IPs»), con el propio servidor permitido y probando en el momento. Se pierde el atajo del 526.
- **Compras en 30 días:** 40 pedidos (35 completados, 3 en proceso, 1 cancelado, 1 reembolsado), 100 POST de pago con 200 y ningún 5xx en las rutas de compra. Activas: transferencia y Stripe.
- **Referrer:** lo llevan los 989 POST de compra de personas; el bot, nunca. Es una pista para Sucuri, no una propuesta.
- **Ritmo del bot el 21-dic:** 547 peticiones, 20 IP, máximo 35 por IP en 9 min; minuto pico, 145 entre todas (7 por IP). Un límite por IP no lo frena (WooCommerce: 25 cada 10 s, desactivado por defecto; solo POST).
- 22-dic 05:08-05:10: hasta 177/min, más rápido que el 21, sin tarea de caída. El 21, en las 13 webs leídas (`cloud1/`), carga baja hasta las 16:56 y atasco desde las 16:57-16:58: refuerza que el bot fue el detonante, no que bastara solo.
- Fichas sin caché: 1,4-3,2 s hasta el primer byte (14 fichas, 22-dic). Certificado de Sucuri: caduca el 13-ene-2027 (caídas 526 por esto el 23-abr sin confirmar, 15-jun y 16-sep-2026).

## Medido (salidas en `~/work/agent-hz498/20261221-caida-cloud1-sg/`)
- Caída del Cloud 1: 21-dic, 16:56:43-17:24:16; CPU 3-4 de 4 núcleos y RAM 7-8,7 de 9 GB. Más CPU: doncopion, luego reformadohogar y artesaniaarabar.
- Bot en doncopion: 21-dic, primeros `batch` 16:56:52, 512 `add-item` hasta las 17:05 (94 con 201, 79 con 400, 339 con 499/502). 22-dic, desde las 05:08: 438 `add-item` (315 con 201, 123 con 400) y 38 `batch`; ninguno con 499/502. No visto en los 30 días anteriores.
- UA: los 950 `add-item` llevan «Chrome/128 Safari/537.36»; «Chrome/154.0.0.0» solo en 37 de 71 `batch`. 7 IP consultadas, una por rango: AS200373 (3xK Tech). Las 185.93.230.x son de Sucuri.
- API de tienda por no-bots en 30 días: 1 `add-item` y 1 `update-customer` (27-nov, desde redes de servidores), 1 `checkout` con 200 desde DIGI (1-dic; no comprobé el pedido). `GET cart`, a diario (258 en 24 días): algo de la web lo llama.
- Vía clásica (`add-to-cart=` o `wc-ajax=add_to_cart`): 1.086-2.170 peticiones al día. No sé cuántas son personas.
- Pedidos: 17-dic 4, 18-dic 9, 19-dic 0, 20-dic 1, 21-dic 2, 22-dic 0 hasta las 13:58.
- Camino: Cloudflare → Sucuri → SiteGround. Los POST a la API de tienda desde agent-hz498 dan 403 de Sucuri (`x-sucuri-block: FBP007`), también con UA de navegador: es la regla «POST sin referrer» (documentación de GoDaddy/Sucuri); un navegador normal lo manda.

## NO comprobado (lo que faltó antes de recomendar nada)
- **Una compra entera** (carrito con producto, pago y correo), en móvil y escritorio.
- Otras cargas a la misma hora, sin analizar: registros de reformadohogar.com (sin acceso), 420 POST a `wp-cron.php` en doncopion en 1 h 40, 350 en artesaniaarabar y sus 535 a `admin-ajax`, purgas de caché de artesaniaarabar (1.768 y 1.828 al día desde el 20-dic), análisis de Solid Security de 16:45 a 17:11.
- Qué ofrecen de verdad los planes de Cloudflare y Sucuri de esta web (límite por ritmo, reto a bots, bloqueo por red), y el límite de peticiones propio de WooCommerce.

## Siguiente paso exacto
1. **Respuestas de Carlos a la lista [2] (22-dic, 17:55):** (1) NO cerrar la entrada directa en SiteGround («no quiero depender de ellos»); se queda así hasta migrar a un sitio con z4stack; preguntó si es mejor dejarlo en SG. (2) Ticket a Sucuri: ENVIADO. (3) Compra de prueba: «no lo veo necesario de momento».
2. Migrar doncopion y Corner Salud: sus bloques en pendientes, sin prisa (Carlos, 22-dic, 18:03).
3. **Sucuri contestó (23-dic); detalle en el Doc de doncopion, 23 dic.** Carlos (23-dic, 17:17): nada de cron de SiteGround (no depender de ningún hosting); Stripe, no es cosa nuestra. No encender el filtro de bots de Sucuri: podría cortar `wp-cron`. Su idea: detectar solo al bot y bloquearlo. Preguntó por qué Cloudflare y no PHP o Apache/nginx. **Espera su OK ([11].1) a un mu-plugin** (`agent-hz498/20261223-doncopion-filtro/z4-carrito-solo-web.php`, sin ejecutar aún): 403 a los POST a `/wc/store/` sin referrer de la propia web (deja pasar Google Pay). Al ponerlo, probar en el momento. Nada cambiado.
4. Registros: firma `web-sg-todas` +30m; SiteGround guarda 30 días.
5. Aviso del certificado: `z4-aviso-programado`, `doncopion-cert-sucuri-20270107`, 7-ene-2027 09:36, General, solo a Carlos.

## Errores del chat anterior, para no repetirlos
- «950 en 9 minutos» (eran 512), «ninguna otra add-item en 30 días» (miré 20 ficheros), «ya no está en Sucuri» (lo está), «el navegador creíble se saltaría el bloqueo» (no lo llevaba ningún `add-item`), «todas las IP del bot» (consulté 7). En Telegram siguen mal; en los Docs, corregidos.
- El de fondo: recomendar un bloqueo en una tienda sin probar antes la compra de un cliente.
- Mío (22-dic, 14:48): di por probable que el bot entró directo y elegí cerrar esa entrada como solución. Los registros lo desmienten. **Orden desde ahora: primero los registros (por dónde entró y qué hizo), después cómo compra un cliente y solo entonces la solución.** (Le dije a Carlos que este orden ya estaba escrito aquí y no lo estaba: añadido el 22-dic, 17:55.)

## Decidido por Carlos (22-dic, 19:17)
- reformadohogar.com: sin leer; pedir acceso solo si hay otra caída.
- Purgas de artesaniaarabar.es: en su próximo mantenimiento.
- `-cierre.md` de la tarea de Telegram: cuando conteste Sucuri.

## Documentación en Drive (sugerencias)
- [Historial de Corner Salud, 22-dic](https://docs.google.com/document/d/1Nbblg1buw6fbs2vwQQaQq10bfSStGzyFDeP20XPy0KI/edit?tab=t.0#heading=h.20uvy9vrutwc) y [Doncopion.es - Documentación Interna](https://docs.google.com/document/d/15VAMor-7NqLy4tViTuPJFId1Xr6u6mkZL_TukdygzxE/edit).
