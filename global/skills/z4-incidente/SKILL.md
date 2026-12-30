---
name: z4-incidente
description: Registro y cierre de un incidente en la web de un cliente (caída, hackeo, fallo que nota el cliente) - en un hackeo, preguntar a Carlos si se guardan pruebas antes de borrar nada; entrada en el historial que empieza con un resumen sin tecnicismos, detalle técnico con cronología y causa, capturas, aviso al equipo por Telegram y relevo. Úsala en cuanto haya un incidente o sospecha de hackeo (antes de tocar nada) y al documentarlo o cerrarlo.
---

# Incidentes: registro y cierre
(Sección O del CLAUDE.md global, movida aquí tal cual el 15-dic-2026.)

## Antes de actuar, el protocolo de Drive, entero
1. **Caída, web lenta, error HTTP o de red, disco lleno o proveedor caído:** [Protocolo de urgencia web](https://docs.google.com/document/d/1tCzM7FHraIHLEZBk_nU9ja1sPu-1YxU4-Y04MkPwFSU/edit). Sus «Primeros pasos» y después el apartado que toque.
2. **Hackeo o malware:** [Protocolo de Respuesta ante Hackeo/Malware Web](https://docs.google.com/document/d/1TIP1ZsET7Ei4Q1AejNP-KoauTRkoLRGuAM-ImMrpYVo/edit) (distingue web con mantenimiento y solo hosting). Manda borrar todo antes de restaurar: **antes de borrar nada, pregunto a Carlos si guardamos pruebas**, con lo que ocupan, la importancia de la web y mi recomendación. Lo decide él en cada caso (Carlos, 24-dic-2026). Mientras no conteste, no borro nada.
3. **PR, además:** [Si la web se cae / urgencia](https://docs.google.com/document/d/1LdeqWRiCh5ciu5GdF9LSKAtLxiXr6hOol_tDBh__PBU/edit?tab=t.0#heading=h.37nsur4yc0wv), que dice reiniciar los contenedores («Solo con eso vale»). **Recordárselo a Carlos en el primer mensaje de la próxima caída de PR:** decide él si se reinicia, con la hora, el error y los registros delante, y si se cambia el protocolo (lo dejó para verlo con contexto; 24-dic-2026). Claude no toca PR sin él.
4. **Avisar al cliente:** los protocolos piden avisarle pronto. Preparo el texto (skill `z4-respuestas-clientes`) y lo envía una persona.

## Reglas de Claude
- **Hackeo o sospecha de hackeo:** contener no espera, pero sin borrar ni reiniciar nada, haya vía libre o no. Si Carlos decide guardar pruebas (punto 2 de arriba): snapshot del disco si se puede y copia de logs con hash. Siempre, `stat` antes de leer un fichero sospechoso (sección I del global). Las copias y pruebas, nunca en agent-hz498 ni en otro servidor nuestro (sección H del global, «Lo de riesgo, aislado»). (Carlos, 19 y 24-dic-2026.)

- **«Sin señales de intrusión», solo tras `~/claude-config/scripts/z4-web-intrusion-mira.sh`** y con todas sus «DUDA n» contestadas en la respuesta o en el historial. En un hackeo confirmado, primero las pruebas. (30-dic-2026, Corner Salud: lo dije sin valorar un `wp-config.php` recién modificado.)

- **Caída: nunca «funciona» ni «ha vuelto», ni se cierra, sin `/usr/local/bin/z4-caida-comprobar <web>` con «VEREDICTO: FUNCIONA»** (estado del monitor en Site24x7, su URL exacta y la portada saltándose la caché). Una portada puede salir de la caché de Cloudflare con el servidor caído. (Carlos, 18 y 20-dic-2026: la caída de IAP se dio por buena mirando la portada en caché.) Detalle y excepciones: `.claude/telegram.md` de agent-hz498, «Caídas». (Repensado por Carlos el 20-dic-2026, tras la caída de IAP de las 16:56: se queda como está.) Los registros se leen con `agent`: `/z4/web/logs/web/` y `z4-logs`. No pedir root para leer.

- **Si la causa parece un bot, un aluvión o un ataque: skill `z4-bots-web`** (orden de pasos antes de bloquear, frenos ya probados y lo descartado).

- **Incidentes (caída, hackeo, fallo que nota el cliente): registro y cierre, siempre así.** (Carlos, 12-dic-2026: la caída de PR por un scraper quedó así y es muy útil para Z4.)
  1. **La entrada va donde está lo que falló, no donde se notó.** Si falla la web o el servidor propio de un cliente, en su historial (sección N). Si falla algo compartido por varias webs (señal: caen a la vez varias webs del mismo servidor o proveedor): SiteGround o sus Cloud, en el [Historial de SiteGround](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit?tab=t.0#heading=h.r326lxd5xwid); otro proveedor, en su apartado de [Servidores & Cloud Computing (Infraestructura)](https://docs.google.com/document/d/1c64ouibsUl_8E22v87xhRqrzJJCd4kXi2la2x2qiY_w/edit?tab=t.0#heading=h.uqnxj5disgzr) si tiene documento propio enlazado ahí, o si no en su «Historial de infraestructura». En el historial de cada cliente VIP afectado, una entrada corta: cuánto duró, que no fue cosa de su web y el enlace. Proveedores Sysadmin es la estrategia de proveedores, no un historial. (Carlos, 24-dic-2026: la caída del Cloud 1 se apuntó entera en Corner Salud, que solo cayó como una más, y después en Proveedores Sysadmin.) La entrada **empieza con un resumen sin tecnicismos**: qué pasó, a quién afectó, cuánto duró y qué hicimos, para que lo entienda cualquiera del equipo.
  2. Después, **el detalle técnico**: cronología con horas, causa (lo comprobado separado de lo deducido; p. ej. «se recuperó sola antes de las reglas»), qué se cambió y cómo se deshace, capturas insertadas en la propia entrada (sección N), lo pendiente y el «Resumen» final.
  3. **Aviso al equipo por Telegram** con el enlace a la entrada, en dos o tres líneas sin jerga (`.claude/telegram.md` de agent-hz498).
  4. **Guardar el estado** (sección P): el siguiente paso en los pendientes y `sync.sh`. Chat nuevo, con su primer mensaje, solo si lo que sigue es otra tarea (desde el 19-dic-2026; antes, siempre relevo y cerrar la sesión).

## Pendiente
- **Próxima caída del Cloud 1 de SiteGround (c121554): recordar a Carlos, en el primer mensaje,** las recomendaciones de SiteGround que dejó para más adelante: Standard PHP en vez de UltraFast y Auto-Scale o más CPU y RAM (Carlos, 27-dic-2026: «no las vamos a hacer por el momento. Si se cae de nuevo recuérdamelo»). Detalle: pendientes de agent-hz498 → «Caída del Cloud 1 de SiteGround del 24-dic» e [Historial de SiteGround, entrada del 27 dic](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit?tab=t.0#heading=h.xr7cmboqj7pl). Se quita cuando se le haya recordado.
