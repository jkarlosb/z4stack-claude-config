---
name: z4-incidente
description: Registro y cierre de un incidente en la web de un cliente (caída, hackeo, fallo que nota el cliente) - en un hackeo, conservar las pruebas antes de contener o limpiar; entrada en el historial que empieza con un resumen sin tecnicismos, detalle técnico con cronología y causa, capturas, aviso al equipo por Telegram y relevo. Úsala en cuanto haya un incidente o sospecha de hackeo (antes de tocar nada) y al documentarlo o cerrarlo.
---

# Incidentes: registro y cierre
(Sección O del CLAUDE.md global, movida aquí tal cual el 15-dic-2026.)

- **Hackeo o sospecha de hackeo: lo primero, conservar las pruebas**, haya vía libre o no: snapshot del disco si se puede, copia de logs con hash y `stat` antes de leer un fichero sospechoso (sección I del global). Después se contiene y por último se limpia. No se borra nada del atacante sin una copia con hash. Las copias y pruebas, nunca en agent-hz498 ni en otro servidor nuestro (sección H del global, «Lo de riesgo, aislado»). (Carlos, 19-dic-2026: solo estaba en la vía libre del global, y fuera de ella nada lo pedía.) *Paso reciente: la próxima vez que se use, recordárselo a Carlos para que lo repiense.*

- **Caída: nunca «funciona» ni «ha vuelto», ni se cierra, sin `/usr/local/bin/z4-caida-comprobar <web>` con «VEREDICTO: FUNCIONA»** (estado del monitor en Site24x7, su URL exacta y la portada saltándose la caché). Una portada puede salir de la caché de Cloudflare con el servidor caído. (Carlos, 18 y 20-dic-2026: la caída de IAP se dio por buena mirando la portada en caché.) Detalle y excepciones: `.claude/telegram.md` de agent-hz498, «Caídas». (Repensado por Carlos el 20-dic-2026, tras la caída de IAP de las 16:56: se queda como está.) Los registros se leen con `agent`: `/z4/web/logs/web/` y `z4-logs`. No pedir root para leer.

- **Si la causa parece un bot o un ataque, en este orden y sin saltar pasos:** (Carlos, 22-dic-2026: doncopion.es. Se le propuso un bloqueo que rompía Google Pay y Apple Pay, y después cerrar una entrada por la que el bot no había pasado.)
  1. **Registros del periodo entero, no una muestra:** qué hizo, cuántas veces y por dónde entró (por Cloudflare o Sucuri, o directo al hosting).
  2. **Cómo compra o contacta un cliente real,** y si usa las mismas peticiones que el bot.
  3. **Solo entonces, las opciones,** con qué le pasa al cliente en cada una. Ningún bloqueo en una tienda o un formulario sin probar antes ese camino. Lo que no esté comprobado se dice como suposición, sin recomendar nada sobre ello.

- **Incidentes (caída, hackeo, fallo que nota el cliente): registro y cierre, siempre así.** (Carlos, 12-dic-2026: la caída de PR por un scraper quedó así y es muy útil para Z4.)
  1. Entrada en el historial del cliente (sección N) que **empieza con un resumen sin tecnicismos**: qué pasó, a quién afectó, cuánto duró y qué hicimos, para que lo entienda cualquiera del equipo.
  2. Después, **el detalle técnico**: cronología con horas, causa (lo comprobado separado de lo deducido; p. ej. «se recuperó sola antes de las reglas»), qué se cambió y cómo se deshace, capturas insertadas en la propia entrada (sección N), lo pendiente y el «Resumen» final.
  3. **Aviso al equipo por Telegram** con el enlace a la entrada, en dos o tres líneas sin jerga (`.claude/telegram.md` de agent-hz498).
  4. **Guardar el estado** (sección P): el siguiente paso en los pendientes y `sync.sh`. Chat nuevo, con su primer mensaje, solo si lo que sigue es otra tarea (desde el 19-dic-2026; antes, siempre relevo y cerrar la sesión).
