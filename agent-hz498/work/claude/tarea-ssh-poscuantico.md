# Tarea: SSH poscuántico - Aviso de OpenSSH
- Chat: «SSH poscuántico - Aviso de OpenSSH · a85452be», https://claude.ai/code/session_01RiKWLk8UN33eZs6wWqCyQd, `claude --resume a85452be-bb6e-5afb-bed8-c625bd975d64`
- Actualizado: 2026-12-31 02:3x. Último «Qué necesito de ti»: [4]; última letra de bloque: Q. Protocolo: no existe para esta revisión (accesos: Protocolo de alta, D; skill z4-accesos-servidor).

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

## Siguiente paso
Cuando Carlos pegue la salida y los certificados: guardarlos en `~/.ssh/z4-<srv>-cert.pub` y `-root-cert.pub`, probar la entrada, inventario y apagar z4studios-com-hz460 (detalle en `pendientes-hz447-y-servidores-que-sobran.md`).

## Espera a Carlos (lista [4])
1 (N) alta en hypervisor-001-hz447 y las dos webs; 2 (O) agent-hz511 para una de las webs; 3 (P) regla de Dolibarr; 4 (Q) aplazar el firewall; 5 (Q) renovar certificados antes del 5-ene.
