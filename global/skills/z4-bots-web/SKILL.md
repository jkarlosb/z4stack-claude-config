---
name: z4-bots-web
description: Bots, aluviones de tráfico, scrapers o sospecha de ataque DDoS en una web de Z4 (sobre todo tiendas WooCommerce y webs que comparten servidor, como el Cloud de SiteGround) - qué mirar antes de bloquear, qué no suele servir, lo ya descartado y los dos frenos ya probados (mu-plugins z4-carrito-solo-web y z4-freno-carga). Úsala en cuanto una caída, una web lenta o un pico de CPU o memoria apunte a bots, cuando alguien hable de bots, ataques, DDoS, scrapers o carritos raros, y siempre antes de proponer un bloqueo.
---

# Bots y aluviones de tráfico en una web
**Protocolo:** [Protocolo de urgencia web → ¿Ataque DDoS? → Aluvión de bots en un WordPress o una tienda WooCommerce](https://docs.google.com/document/d/1tCzM7FHraIHLEZBk_nU9ja1sPu-1YxU4-Y04MkPwFSU/edit?tab=t.0#heading=h.np75gahvoar4). Léelo entero, con sus enlaces. Si además hay caída, la skill `z4-incidente` sigue mandando en el registro, `z4-caida-comprobar` y el aviso.

## En este orden, sin saltar pasos
(Movido de `z4-incidente` el 27-dic-2026. Carlos, 22-dic-2026: doncopion.es. Se le propuso un bloqueo que rompía Google Pay y Apple Pay, y después cerrar una entrada por la que el bot no había pasado.)
1. **Registros del periodo entero, no una muestra:** qué hizo, cuántas veces y por dónde entró (por Cloudflare o Sucuri, o directo al hosting). Además de contar peticiones, **sumar los segundos de PHP**: pasan por PHP las MISS, BYPASS, EXPIRED y los POST; las HIT casi no cuestan (24-dic-2026: el bot con más peticiones no fue el que tumbó el servidor). Procesos PHP a la vez ≈ segundos de PHP de cada minuto / 60: así se compara con un día normal.
2. **Cómo compra o contacta un cliente real,** y si usa las mismas peticiones que el bot.
3. **Solo entonces, las opciones,** con qué le pasa al cliente en cada una. Ningún bloqueo en una tienda o un formulario sin probar antes ese camino. Lo que no esté comprobado se dice como suposición, sin recomendar nada sobre ello.

## Frenos ya probados: lo primero que se mira si encaja
Los dos son un mu-plugin: viajan con la web, no dependen del hosting y se quitan borrando el fichero.
- **`z4-carrito-solo-web.php`** (doncopion.es, desde el 23-dic-2026): 403 a los POST a `/wc/store/` sin referer de la propia web. Para un bot que repite una petición que un cliente real no hace así. Código: `claude-config/doncopion-2020-hz427/scripts/`.
- **`z4-freno-carga.php`** (artesaniaarabar.es, desde el 27-dic-2026): 503 al momento si ya hay `$huecos` (6) páginas cargándose para visitantes sin sesión; nunca frena sesión, carrito, pago, cuenta, `wp-json`, wc-ajax, cron ni panel; registra en `z4-freno/rechazos.log`, fuera de `public_html`. Para un aluvión repartido entre muchas IP. Código: `claude-config/artesaniaarabal-es-hz479/scripts/`.
- **Para llevarlos a otra web** (plan y OK de Carlos, como todo cambio en una web): copiar a `claude-config/<servidor>/scripts/`; ajustar las rutas que no se frenan (carrito, pago y cuenta con los nombres de esa web) y `$huecos` a lo normal medido en sus registros; medir antes y después con la misma prueba desde fuera (ejemplo: `~/work/agent-hz498/20261224-caida-cloud1-sg/medir-freno.sh`); probar el 503 con la cabecera `X-Z4-Prueba-Freno` (solo vale desde 54.38.78.60) y que carrito, pago y avisos de Stripe no reciben 503; `z4-caida-comprobar`; documentar cómo se quita.
- Lo que no cubre ninguno: la página de acceso oculta pasa por el freno por carga (en un aluvión, un administrador puede no entrar) y la memoria por proceso no está medida.

## Ya descartado o aparcado (no volver a proponerlo sin un dato nuevo)
- Cron real del hosting en vez de wp-cron: NO (Carlos, 23-dic-2026: «No pienso depender de SG ni de ningun hosting…»).
- Bloquear por IP, rango o número de peticiones: el 24-dic ninguna IP del bot pasó de 12 peticiones por PHP en casi una hora.
- Standard PHP y Auto-Scale de SiteGround: aparcados por Carlos el 27-dic-2026; se le recuerdan si el Cloud 1 cae otra vez (`z4-incidente`, «Pendiente»).

## Casos, para leer su detalle
- doncopion.es, 21 al 23-dic-2026: [Doncopion.es, 23 dic](https://docs.google.com/document/d/15VAMor-7NqLy4tViTuPJFId1Xr6u6mkZL_TukdygzxE/edit?tab=t.0#heading=h.mj5th2walk34).
- artesaniaarabar.es, 24 y 27-dic-2026: [Historial de SiteGround, 27 dic](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit?tab=t.0#heading=h.d837k3rit1kw).
- PR, scraper del 12-dic-2026: reglas en Cloudflare, en el historial de PR.
