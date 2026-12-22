# Tarea: doncopion.es - que un cliente pueda comprar siempre, y qué hacer con el bot que coincidió con la caída del 21-dic
Chat: «doncopion compra y bot - que un cliente compre bien y qué solución aplicar», https://claude.ai/code/session_01RiKWLmvjiaTJQyVemeR5eu, `claude --resume 9b42a8b9-8c46-571a-a36d-6d8d7086dd0d` (desde el 22-dic-2026, 14:37). Chat anterior: tg-caida-corner-salud-20261221-1703, https://claude.ai/code/session_01RiKWLnzVU6jLy5TyEPtEnZ, `claude --resume 0be2b5be-48d0-4184-aa5b-4f4330a0002a`. Actualizado: 22-dic-2026, 14:48. Último «Qué necesito de ti» del chat anterior: [9].

## Objetivo (Carlos, 22-dic, relevo)
Literal: «Lo que quiero es que me expliques POR QUÉ decides aplicar esa solución y no otra. No me convence para nada todo lo que has hecho, demasiados errores y decisiones equivocadas que no me convencen, porque no las explicas bien y sobre todo me hace dudar que Doncopion funcione perfecto para un cliente humano que es lo principal».
1. **Lo principal: que un cliente humano compre sin problemas en doncopion.es**, hoy y con cualquier medida puesta.
2. Explicar qué solución y por qué esa y no otra, con todas las opciones delante.

## Decisiones y estado
- **La regla de Cloudflare propuesta (bloquear POST a `cart/add-item` y `batch` + AS200373) está RETIRADA como recomendación.** Carlos dio OK a bloquear `cart/add-item` a las 14:11, con datos míos que estaban mal; después dijo que no le convence. Ese OK ya no vale. No sé si llegó a poner algo: preguntárselo lo primero y, si está puesta, recomendar quitarla hasta probar la compra.
- Nada cambiado en servidores ni webs. Todo fue lectura.
- Carlos, 14:04: un bloqueo a medida de un bot es un parche. 14:17: seguir por la app, sin escribir en URGENCIAS.
- Migrar Corner Salud: otra tarea, `20261222-1411-corner-salud-migracion`. No tocarla desde aquí.

## Comprobado por el chat nuevo (22-dic, 14:37-14:48; `~/work/agent-hz498/20261222-doncopion-compra/`; solo lectura, nada llegó a añadirse)
- **Cómo añade un cliente:** botón normal = formulario clásico (POST a la propia ficha), no la API de tienda. Visto en navegador con el calendario de sobremesa (escritorio), cortando la petición. Página de pago: clásica (shortcode), no bloques. Carrito y pago con producto dentro: SIN probar.
- **Google Pay, Apple Pay y Link (Stripe) sí usan la API de tienda:** `cart/add-item` si el cliente está identificado y el producto es simple (los de variaciones, `wc-ajax`), y `checkout` siempre. Sin identificar, el botón pide entrar o crear cuenta. Sale del código `express-checkout.js`; no pagado de verdad. **Bloquear `cart/add-item` rompía esa compra.**
- **Fallo que impide comprar hoy (sin relación con el bot):** «Cojín Papá 4 Fotos» (16486): el campo «Indica el tiempo» tiene «solo letras» y rechaza su propio texto, números y espacios; probado. «Cojín Tiempo» (16416) y «Cojín Momentos» (15933) tienen el mismo ajuste (leído, no probado). Mirados 13 cojines de 221 productos.
- **El hosting (34.175.236.67) responde directo, sin Cloudflare ni Sucuri** (GET 200). En 2023 Maka lo cerró en `.htaccess` a las IP de Sucuri; hoy no está cerrado. `FBP007` de Sucuri = POST sin referrer: el bot no llevaba referrer y pasó, así que PROBABLEMENTE entró directo (sin confirmar: 24 de sus 547 peticiones salen con IP 185.93.x, de Sucuri).
- **Ritmo del bot el 21-dic:** 547 peticiones, 20 IP, máximo 35 por IP en 9 min; minuto pico, 145 entre todas (7 por IP). Un límite por IP no lo frena (WooCommerce: 25 cada 10 s, desactivado por defecto; solo POST).
- 22-dic 05:08: volumen parecido y ninguna tarea de caída abierta. La causa única «bot» sigue sin probarse.
- Fichas sin caché: 1,4-3,2 s hasta el primer byte (14 fichas, 22-dic). Certificado de Sucuri: caduca el 13-ene-2027 (caídas 526 por esto el 23-abr sin confirmar, 15-jun y 16-sep-2026).
- **Siguiente:** firma `web-sg-todas` y `lee.sh` (origen del bot, `.htaccess`, pagos por código en 30 días, productos con «solo letras», pedidos por método). Después, plan de compra de prueba con OK de Carlos.

## Medido (salidas en `~/work/agent-hz498/20261221-caida-cloud1-sg/`)
- Caída del Cloud 1: 21-dic, 16:56:43-17:24:16; CPU 3-4 de 4 núcleos y RAM 7-8,7 de 9 GB. Más CPU: doncopion, luego reformadohogar y artesaniaarabar.
- Bot en doncopion: 21-dic, primeros `batch` 16:56:52, 512 `add-item` hasta las 17:05 (94 con 201, 79 con 400, 339 con 499/502). 22-dic, desde las 05:08: 438 `add-item` (315 con 201, 123 con 400) y 38 `batch`; ninguno con 499/502. No visto en los 30 días anteriores.
- UA: los 950 `add-item` llevan «Chrome/128 Safari/537.36»; «Chrome/154.0.0.0» solo en 37 de 71 `batch`. 7 IP consultadas, una por rango: AS200373 (3xK Tech). Las 185.93.230.x son de Sucuri.
- API de tienda por no-bots en 30 días: 1 `add-item` y 1 `update-customer` (27-nov, desde redes de servidores), 1 `checkout` con 200 desde DIGI (1-dic; no comprobé el pedido). `GET cart`, a diario (258 en 24 días): algo de la web lo llama.
- Vía clásica (`add-to-cart=` o `wc-ajax=add_to_cart`): 1.086-2.170 peticiones al día. No sé cuántas son personas.
- Pedidos: 17-dic 4, 18-dic 9, 19-dic 0, 20-dic 1, 21-dic 2, 22-dic 0 hasta las 13:58.
- Camino: Cloudflare → Sucuri → SiteGround. Los POST a la API de tienda desde agent-hz498 dan 403 de Sucuri (`x-sucuri-block: FBP007`), también con UA de navegador: es la regla «POST sin referrer» (documentación de GoDaddy/Sucuri); un navegador normal lo manda.

## NO comprobado (lo que faltó antes de recomendar nada)
- **Que una persona pueda comprar:** ficha → añadir al carrito → cambiar cantidad → carrito → pago, en móvil y escritorio, y con qué peticiones lo hace (¿usa `add-item` o `batch`?). WooCommerce usa esa API en sus bloques: bloquearla podría romper el carrito.
- Que el bot causara la caída: coincide en el minuto, pero el 22-dic hizo un volumen parecido y doncopion siguió respondiendo, y la caída duró 19 min más que el bot. No miré si otras webs cayeron el 22-dic a las 05:08.
- Otras cargas a la misma hora, sin analizar: registros de reformadohogar.com (sin acceso) y noroestesalud.com (sin leer), 420 POST a `wp-cron.php` en doncopion en 1 h 40, 350 en artesaniaarabar y sus 535 a `admin-ajax`, purgas de caché de artesaniaarabar (1.768 y 1.828 al día desde el 20-dic), análisis de Solid Security de 16:45 a 17:11.
- Qué ofrecen de verdad los planes de Cloudflare y Sucuri de esta web (límite por ritmo, reto a bots, bloqueo por red), y el límite de peticiones propio de WooCommerce.

## Siguiente paso exacto
1. Preguntar a Carlos si puso alguna regla en Cloudflare o Sucuri.
2. Leer los historiales de doncopion (caída del 19-oct y sus bloqueos, ficha y «Testplan») y de Corner Salud (entradas del 21 y 22-dic).
3. Solo lectura: averiguar cómo añade al carrito y paga la web (bloques o clásico). La compra de prueba en producción (crea carrito y quizá pedido): plan y OK de Carlos antes.
4. Con eso, mapa de opciones (no hacer nada y vigilar, límite por ritmo, reto a bots, bloqueo por red, bloqueo por función, límite en WooCommerce, más capacidad, separar webs): para cada una, qué le pasa a un cliente real, qué frena, qué no, coste y vuelta atrás. Recomendar una y decir por qué no las demás.
5. Los registros piden firma nueva de Carlos (`web-sg-todas`, corta); la del 22-dic caducó a las 14:26. SiteGround guarda 30 días: los del 21-dic, hasta cerca del 20-ene-2027.

## Errores del chat anterior, para no repetirlos
- «950 en 9 minutos» (eran 512), «ninguna otra add-item en 30 días» (miré 20 ficheros), «ya no está en Sucuri» (lo está), «el navegador creíble se saltaría el bloqueo» (no lo llevaba ningún `add-item`), «todas las IP del bot» (consulté 7). En Telegram siguen mal; en los Docs, corregidos.
- El de fondo: recomendar un bloqueo en una tienda sin probar antes la compra de un cliente.

## Pendiente de respuesta de Carlos (lo pregunta el chat nuevo, cuando toque)
- Añadir a la skill `z4-incidente` la medida contra estos errores (tres líneas; y una más: ningún bloqueo en una tienda sin probar antes la compra).
- Acceso a reformadohogar.com para leer sus registros.
- Purgas de caché de artesaniaarabar.es: ahora o en su mantenimiento.
- La tarea de Telegram sigue abierta: falta su `-cierre.md`.

## Documentación en Drive (sugerencias)
- [Historial de Corner Salud, 22-dic](https://docs.google.com/document/d/1Nbblg1buw6fbs2vwQQaQq10bfSStGzyFDeP20XPy0KI/edit?tab=t.0#heading=h.20uvy9vrutwc) y [Doncopion.es - Documentación Interna](https://docs.google.com/document/d/15VAMor-7NqLy4tViTuPJFId1Xr6u6mkZL_TukdygzxE/edit).
