---
name: z4-avisos
description: Avisos y vigías de Z4 (OVH, webs caídas, correos, fechas) - qué hay ya montado, dónde corre y por dónde avisa. Úsala cuando Carlos, Aida o Nuria digan «avísame cuando…», «vigila…» o «recuérdame…», y antes de crear, cambiar, reactivar o parar un aviso, un vigía o un cron nuestro.
---
# Avisos y vigías de Z4
Sin protocolo de Drive; se documentan en [Agentes IA → Historial general](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit).

## Dónde corre
- **En agent-hz498, como `agent`, sin root. Nunca en staging-hz499** (Carlos, 27-dic-2026: «vamos a dejar de ir ejecutando allí cosas importantes porque no es tan seguro como el tuyo»).
- Si necesita secretos o datos de una web sospechosa, tampoco en agent-hz498 (global, H): se pregunta a Carlos dónde.

## Antes de montar uno, mirar si ya existe
Lo que corre hoy: `systemctl --user list-timers --all`. Código y cómo pararlo: cabecera de cada script en `claude-config/agent-hz498/scripts/`.

| Para | Script |
|---|---|
| Mensaje a una fecha | `z4-aviso-programado` |
| Llega un correo que se espera | `z4-correo-espera` |
| OVH: stock de VPS-1 en Europa con disco adicional (parado desde el 31-dic-2026) | `z4-vigila-vps-ovh` |
| OVH: fallos de Email Pro | `z4-ovh-vigia` |
| Webs caídas | `z4-site24x7-vigia` (skill `z4-webs-prioridad`) |
| Correos de soporte@ | `z4-soporte-vigia` |
| Sesiones paradas en un menú | `z4-menu-vigia` |
| Versiones de Claude Code | `z4-claude-version-vigia` |
| Tamaño de instrucciones y pendientes | `z4-cerebro-aviso` |
| Caducidad del inicio de sesión de Claude (Zerebro y Zentralita) | `z4-login-vigia` |
| Plugins con fallos de seguridad (correos de Solid Security) | `z4-solid-vigia` |
| WordPress en versiones sin parche | `z4-wp-version-vigia` |
| Respaldo `claude-config` con algo sin subir a GitHub más de 24 h | `z4-claude-config-vigia` |

Los que se quitaron están en git: `git log --all -- '*<nombre>*'`.

## Al montarlo
1. Temporizador de systemd de usuario, habilitado: sobrevive a un reinicio. Nunca `systemd-run`.
2. Telegram: General del grupo del equipo, con mención solo a quien tenga que actuar. URGENCIAS, solo para urgencias.
3. Avisa solo si hay algo nuevo, y también si lleva horas sin poder mirar.
4. Skill `z4-probar-scripts` antes de darlo por bueno, y un mensaje de prueba real.
5. En estado.md, qué vigila y cuándo se para.
6. Al montar, cambiar o parar uno (también un hook): regenerar la hoja [Vigías y hooks](https://docs.google.com/spreadsheets/d/1XXgFZ5ADNUnrlfrDKjFOLkci0UqGncOWIPRj38Tyn_U/edit) con `z4-vigias-lista.py --json` y `z4-vigias-hoja.py` (los pasos, en la cabecera del segundo) y apuntar en `z4-vigias-notas.tsv` dónde avisa y dónde está documentado. La hoja temporal de cada carga va a la papelera al terminar (OK de Carlos, 2-ene-2027).
