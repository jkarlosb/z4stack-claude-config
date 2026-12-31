# Tarea: SSH poscuántico - Aviso de OpenSSH
- Chat: «SSH poscuántico - Aviso de OpenSSH · a85452be», https://claude.ai/code/session_01RiKWLk8UN33eZs6wWqCyQd, `claude --resume a85452be-bb6e-5afb-bed8-c625bd975d64`
- Actualizado: 2026-12-31 01:38. Último «Qué necesito de ti»: [2]; última letra de bloque: H. Protocolo: no existe para esta revisión (accesos: Protocolo de alta, D; skill z4-accesos-servidor).

## Objetivo
Saber si el aviso poscuántico de OpenSSH (scp -3 con pr-elcorreodelorinoco-hz442, 31-dic) importa a Z4 y si trabajamos bien con SSH.

## Alcance y aprobado por Carlos
- «Solo lectura: no cambies nada sin mi OK.» En SiteGround, parar al primer fallo. En PR (hz492) no entrar. Documentar el resultado.
- Ningún otro OK.

## Hecho
- Medida del 31-dic, 01:30: 8 servidores con lectura, sin fallos ni cambios. Con aviso: pr-elcorreodelorinoco-hz442, pr-blogelcerebrodeaparicio-hz438 y pr-diazaparicio-hz441. Los otros 5 y SiteGround, bien.
- Creadas fichas/.claude/diazaparicio.com.md y blog.elcerebrodeaparicio.com.md (las pedía el hook z4-ficha).

- Drive (sugerencias): Hardening → «Aviso post-quantum de OpenSSH» (`#heading=h.44vlgnb7afzm`), Protocolo de alta (A.4) y Agentes IA → «Las CA». Pendientes, prioridades (grupo 12) y estado, al día.

## Siguiente paso
Esperar las decisiones de Carlos y hacer solo lo que apruebe; cada una está en `pendientes-ssh-poscuantico.md`.

## Espera a Carlos (lista [2])
1 (C) no silenciar el aviso; 2 (D) mirar z4studios-com-hz460; 3 (D, H) Dolibarr de PR: lectura (tanda 3) y después plan; 4 (E, H) adelantar el firewall de SSH, con piloto en staging-hz499 y sin tocar el 22922 (git de Z4) hasta saber quién lo usa; 5 (F) fecha para el plan de llaves.
