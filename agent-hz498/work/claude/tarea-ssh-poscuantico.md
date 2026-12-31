# Tarea: SSH poscuántico - Aviso de OpenSSH
- Chat: «SSH poscuántico - Aviso de OpenSSH · a85452be», https://claude.ai/code/session_01RiKWLk8UN33eZs6wWqCyQd, `claude --resume a85452be-bb6e-5afb-bed8-c625bd975d64`
- Actualizado: 2026-12-31 15:15. Último «Qué necesito de ti»: [6]; última letra de bloque: AB. Protocolo: no existe para esta revisión (accesos: Protocolo de alta, D; skill z4-accesos-servidor).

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

## Siguiente paso
Según su respuesta a la lista [6]. Certificados root de las dos webs: hasta las 15:39 del 31-dic; después, firma nueva.
- Propuesta de work/CLAUDE.md sin aplicar: `~/work/agent-hz498/20261231-claude-md-servidores/`. Al aplicarla: Edit (no copiar encima), líneas 10 y 15 de `z4-accesos-servidor/SKILL.md`, puntero en `z4-google-docs/SKILL.md`, la mención «Edición directa» del global (sección N, con su diff) y aviso a los chats abiertos.
- Sin avisar del reparto al chat «Gestor de tareas pendientes · 322057bf» (SendMessage: no alcanzable; send_message: rechazado por dispositivo de confianza). Está en los pendientes de Zecretario, Corner y agent-hz511.

## Espera a Carlos (lista [6])
1 (W) limpiar iosxtreme.com y bloquear a yago y macconian en las dos máquinas; 2 (W) aviso al equipo por Telegram; 3 (X) las dos webs a estáticas; 4 (Z) nombre e IP del VPS-2; 5 (AA) frecuencia de copias; 6 (AA) dónde está la copia de foros de 2025; 7 (AB) aplicar el diff de work/CLAUDE.md.
