---
name: z4-incidente
description: Registro y cierre de un incidente en la web de un cliente (caída, hackeo, fallo que nota el cliente) - entrada en el historial que empieza con un resumen sin tecnicismos, detalle técnico con cronología y causa, capturas, aviso al equipo por Telegram y relevo. Úsala en cuanto haya un incidente y al documentarlo o cerrarlo.
---

# Incidentes: registro y cierre
(Sección O del CLAUDE.md global, movida aquí tal cual el 15-dic-2026.)

- **Incidentes (caída, hackeo, fallo que nota el cliente): registro y cierre, siempre así.** (Carlos, 12-dic-2026: la caída de PR por un scraper quedó así y es muy útil para Z4.)
  1. Entrada en el historial del cliente (sección N) que **empieza con un resumen sin tecnicismos**: qué pasó, a quién afectó, cuánto duró y qué hicimos, para que lo entienda cualquiera del equipo.
  2. Después, **el detalle técnico**: cronología con horas, causa (lo comprobado separado de lo deducido; p. ej. «se recuperó sola antes de las reglas»), qué se cambió y cómo se deshace, capturas insertadas en la propia entrada (sección N), lo pendiente y el «Resumen» final.
  3. **Aviso al equipo por Telegram** con el enlace a la entrada, en dos o tres líneas sin jerga (`.claude/telegram.md` de agent-hz498).
  4. **Guardar el estado y relevo** (sección P): el siguiente paso en los pendientes, `sync.sh`, el primer mensaje para la sesión nueva y cerrar esta sesión.
