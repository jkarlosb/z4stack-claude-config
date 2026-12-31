# Tarea: SSH poscuántico - Aviso de OpenSSH
- Chat: «SSH poscuántico - Aviso de OpenSSH · a85452be», https://claude.ai/code/session_01RiKWLk8UN33eZs6wWqCyQd, `claude --resume a85452be-bb6e-5afb-bed8-c625bd975d64`
- Actualizado: 31-dic, 18:13. Último «Qué necesito de ti»: [8]; última letra de bloque: AJ. Protocolos: alta de servidores (D) y Respuesta ante hackeo.

## Objetivo
Saber si el aviso poscuántico de OpenSSH (scp -3 con pr-elcorreodelorinoco-hz442, 31-dic) importa a Z4 y si trabajamos bien con SSH.

## Alcance y aprobado por Carlos
- «Solo lectura: no cambies nada sin mi OK.» En SiteGround, parar al primer fallo. En PR (hz492) no entrar. Documentar el resultado.
- 31-dic, 02:0x: OK a dejar visible el aviso; OK al firewall con dudas (cómo entra él); OK a dejar el plan de llaves para 2027, con aviso por Telegram.

## Hecho
- Medida del 31-dic, 01:30: 8 servidores con lectura, sin fallos ni cambios. Con aviso: pr-elcorreodelorinoco-hz442, pr-blogelcerebrodeaparicio-hz438 y pr-diazaparicio-hz441. Los otros 5 y SiteGround, bien.
- Creadas fichas/.claude/diazaparicio.com.md y blog.elcerebrodeaparicio.com.md (las pedía el hook z4-ficha).

- Drive (sugerencias): Hardening → «Aviso post-quantum de OpenSSH» (`#heading=h.44vlgnb7afzm`), Protocolo de alta (A.4) y Agentes IA → «Las CA». Pendientes, prioridades (grupo 12) y estado, al día.

- Aviso de Telegram `plan-llaves-ssh-20270301` (1-mar-2027, 09:41). Entrada en HZ447 (Drive, sugerencia). Pendientes nuevos: `pendientes-hz447-y-servidores-que-sobran.md`.

## Respuestas de Carlos a la lista [3] (31-dic, ~02:20)
1 «a, preparalo todo» (alta en hypervisor-001-hz447 y apagar z4studios-com-hz460); 2 migrar las dos webs con vía libre (tarea propia); 3 Dolibarr VIP, pero una caída corta no es grave; 4 firewall solo si es muy seguro, y mudanza a agent-hz511 aplazada.

## Respuestas de Carlos a la lista [4] (31-dic, 02:3x)
1 alta hecha y firmada; 2 agent-hz511, para una web más importante, no esas dos; 3 OK a la regla de Dolibarr (escrita en el global); 4 Zecretario como segunda entrada, y Zecretario podría ir en agent-hz511; 5 certificados firmados (instalados y probados).

## Respuestas de Carlos a la lista [5] (31-dic, ~14:59)
1 OK, hecho a las 15:00 (hipervisor asegurado, VM 103 apagada); 2 copias sí, «cada mucho tiempo»; 3 altas hechas y firmadas, inventario hecho; 4 «¿Y si las ponemos estáticas? ¿eso cuesta dinero?»; 5 «a»: Zecretario en agent-hz511 y el VPS-2 nuevo para Corner Salud; 6 pide sacar los datos de servidores de work/CLAUDE.md a una skill o documento.

## Respuestas de Carlos a la lista [6] (31-dic, 17:47)
1 OK, mirando antes otras sesiones, y quiere saber quién, cómo y qué enlaces: HECHO; 2 OK: enviado (mensaje 1653); 3 vía libre para las dos estáticas; 4 captura del VPS-2, el número lo saco yo: hz514; 5 OK, git semanal, pide opinión; 6 la copia de 2025 da igual; 7 OK, con descripción que haga abrir la skill siempre: aplicado.

## Hecho con work/CLAUDE.md
De 13.325 a unos 6.400 caracteres; `servidores.md` y `edicion-directa.md` en sus skills; global, sección N. Antes: `~/work/agent-hz498/20261231-claude-md-servidores/*.antes`. Prueba en 5 sesiones nuevas: abre la skill al pedir entrar en un servidor o un alias; no la abrió al preguntar un dato con ssh prohibido.

## Siguiente paso
Lo de la lista [7]. Las estáticas siguen en `tarea-migracion-iosxtreme-smarttvnoticias.md`.

## Espera a Carlos (lista [8])
1 (AC) control automático (hook) para no volver a decir que una web «no tiene copias» sin mirar Drive.

2 (AJ) firma `root-iosxtreme` de 60 min para parar la generación en bucle y rehacer lo que falta.

## Para la lista [9], en cuanto conteste (skill z4-error: ninguna otra pregunta hasta cerrar el error)
- Token de Cloudflare para smarttvnoticias.com.
- Firmas de 60 min: `root-iosxtreme` y `root-staging` (copia de iosxtreme) y, en la misma tanda, `root-resources` y `root-foros` (primera copia a mano); y crear en «Backups webs» las carpetas `resources-hz458` y `foros-hz470`.
- Hook que, en la primera orden de SSH de un chat, obligue a leer `servidores.md`.
