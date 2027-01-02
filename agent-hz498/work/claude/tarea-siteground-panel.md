# Tarea: acceso de Claude al panel de SiteGround con `z4agente@` (ticket 5191488)
Chat: «SiteGround panel - acceso de z4agente@ (ticket 5191488) · f39f9f5b» — https://claude.ai/code/session_01RiKWLmvpgLZuWoGRLy7snY — id local `f39f9f5b-7e1c-5e18-ba79-ec09e82d80f5`. Creado el 29-dic-2026, tras compactar (la tarea empezó el 22-dic). Detalle: `pendientes-navegador-para-claude.md` (antes en `pendientes.md`, partido el 29-dic) → entrada «22-dic-2026, 14:42 — Panel de SiteGround con `z4agente@`».
Formato: leer `~/.claude/output-styles/z4-formato.md` al retomar o tras compactar.
Regla nueva (global, D, 30-dic-2026): «Ahorrarle tiempo a Carlos, no al revés»: antes de pedirle algo, buscar cómo hacerlo yo; si falta un medio, proponer el medio con su coste. Aquí: a Carlos, solo el código 2FA y la decisión de cerrar el ticket.
Reglas nuevas (1 y 2-ene-2027): «Consigliere crítico» (global, A: antes de ejecutar una idea o decisión de Carlos, decirle lo débil y qué haría yo) y «Plan, rodaje y mejora, en bucle» (Filosofía). Al documentar en Drive, skill `z4-google-docs`: cuatro piezas enlazadas en los dos sentidos (H1 del tema, protocolo, registro, Índice General).

## Objetivo
Saber si Claude (agent-hz498, 54.38.78.60) puede entrar en el Área de Cliente de SiteGround (https://login.siteground.com/) como colaborador `z4agente@gmail.com`, con 2FA en el móvil de Carlos. Si SiteGround no da una exención, cerrar el ticket y seguir el panel a mano (Carlos o Nuria).

## Alcance
- Ticket 5191488 (boxseo.es, lo lleva Nuria). Solo pruebas de login: una carga, un intento, y como mucho un reintento más tarde (regla H de Playwright; la misma IP se usa para el SSH a las webs de SiteGround).
- Fuera: revivir el navegador para Claude (aparcado el 15-dic; es estructural, decide Carlos).

## Aprobado por Carlos
- 22-dic: «puedes probar si puedes entrar ya al panel de admin de Siteground con tu cuenta de usuario z4agente@?» → un intento.
- 27-dic: volvió a guardar la contraseña en `~/.config/z4/siteground-colaborador` (21:01:47) y respondió «4. Avisa»: me avisa él cuando conteste SiteGround. **No preguntarle por la respuesta** (como en el ticket 5196599: «NO me preguntes más, cuando conteste te avisaré», 24-dic).
- 27-dic, 21:08: «Enviado por mí, a nombre de Nuria. A esperar que contesten, te archivo y te aviso».

## Hecho
- 22-dic, 14:41:46 CET: intento → 424 «Invalid Data» en `POST client-token.siteground.com/v1/auth/client-token` (igual que el 15-dic).
- 27-dic, 20:53: una carga con el POST interceptado y abortado (no llegó a SiteGround): el cuerpo lleva `recaptcha_token` (~2340 car.) y `pow_token` (~112), generados por el JS de la página → no se puede reproducir con curl.
- 27-dic, 21:02:40 CET: intento con la contraseña nueva → mismo 424. Contraseña descartada; la causa es la validación antibots (reCAPTCHA + prueba de trabajo), no un bloqueo de IP.
- Respuesta al ticket redactada y enviada por Carlos (a nombre de Nuria) el 27-dic, 21:08.
- Ficheros (600): `~/work/agent-hz498/20261222-sg-login-prueba/` (`sg_login_prueba.py`, `sg_login_campos.py`, `login.log`, `campos-20261227-2053.log`, `login-20261227-2102.log`, `tras-enviar.png`).

## Siguiente paso
Esperar el aviso de Carlos. Con la respuesta de SiteGround:
- Si dan exención: un solo intento con `sg_login_prueba.py` (Carlos pone el código 2FA).
- Si no: recomendar cerrar el ticket y seguir a mano.
- En los dos casos, documentar en Drive (Proveedores Sysadmin y Agentes IA, sección O) y cerrar con «Qué falta». Antes de escribir, leer `~/.claude/skills/z4-google-docs/edicion-directa.md` (desde el 31-dic la lista de edición directa vive ahí, no en `~/work/CLAUDE.md`).

## Espera a Carlos
- La respuesta de SiteGround al ticket 5191488 (avisa él).
- Último número de «Qué necesito de ti» usado: [4]; última letra de bloque: C (letras corridas desde el 30-dic; la siguiente, D). Abierta: pregunta 4 (bloque B del 29-dic), excepción «avisaré yo» en el estilo de formato, a/b.
