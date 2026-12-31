# Tarea: migrar iosxtreme.com y smarttvnoticias.com a su propio VPS
- Chat: aún sin chat propio; se abre con `z4-abre-chat.sh` cuando haya acceso e inventario. Origen: Sesión «SSH poscuántico - Aviso de OpenSSH», https://claude.ai/code/session_01RiKWLk8UN33eZs6wWqCyQd, id local `a85452be-bb6e-5afb-bed8-c625bd975d64`.
- Actualizado: 2026-12-31 02:3x. Protocolo: [Protocolo de migración de webs](https://docs.google.com/document/d/1Bo5gOtsx87HFUmUby-6q_NipNL1-WpW4rGPE-AXEZa8/edit), camino 2 (a z4stack). Skill `z4-migracion-web`.

## Objetivo
Sacar las dos webs de hypervisor-001-hz447 (máquinas z4-iosxtreme-com-hz472 y z4-smarttvnoticias-com-hz473), cada una a su VPS con z4stack, para poder dar de baja el dedicado.

## Aprobado por Carlos (31-dic-2026, ~02:20), literal
«Sí, porque son importantes para el SEO, podemos meterlas en VPS-1 cada una. Lo haces tú todo con un via libre reglas z4 ahora que ya usas bien y te adhieres a los protocolos de Z4 y usas skills.»
- Siguen siendo suyos: la compra, las firmas, el token de Cloudflare, la hora del corte (skill y protocolo) y lo irreversible.

## Datos
- Ubuntu 22.04, WordPress 6.1.1, SSH 22400. **Disco virtual entero: 30 GB (iosxtreme) y 20 GB (smarttvnoticias), medido en Proxmox el 31-dic: caben en un VPS-1 (40 GB).** Lo que ocupa la web, sin medir. iosxtreme tuvo el disco lleno el 30-nov (binlogs).
- El 3-dic Carlos decidió fusionar ipadforos + iosxtreme y smarttvforos + smarttvnoticias conservando los dominios (`foros-hz470/.claude/pendientes.md`, punto 12). No estorba a la migración.
- El vigía `z4-vigila-vps-ovh` busca solo el VPS-1 de Corner Salud (otra sesión): no pisarlo; ampliarlo cuando se sepa el tamaño.
- agent-hz511 no es para estas webs (Carlos, 31-dic: «para una web que sea más importante o necesite más recursos, no esas»). Hacen falta dos VPS-1.

## Siguiente paso
Alta de Claude en las dos máquinas (paquete listo, `pendientes-hz447-y-servidores-que-sobran.md`), inventario en solo lectura, elegir VPS y escribir el plan con su tabla «Fuera del protocolo».
