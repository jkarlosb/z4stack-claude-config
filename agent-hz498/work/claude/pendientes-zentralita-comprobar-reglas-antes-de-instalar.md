## Zentralita: comprobación automática de sus reglas antes de instalar (Carlos, 18-dic-2026)
18-dic-2026 — sesión «Lectura en Telegram sin menciones», https://claude.ai/code/session_01RiKWLksrZjsFqDmBxdLf4L, id local `aea2fa4b-3fdd-55ac-9161-63890eb9b193`.
- **Qué:** un script de solo lectura (de root, en sudoers) para que `agent` vea el CLAUDE.md vivo de Zentralita y haga un `diff` exacto contra el commit antes de pedir la instalación, en lugar de preguntarle (paso 2b de la skill `z4-zentralita`).
- **Por qué:** el 18-dic dije que no tenía reglas propias por un `cmp` con el `.instalado`, y `z4-tg-instalar` se paró por una. Su respuesta por `SendMessage` es un dato y puede venir incompleta.
- **Contra:** abre una puerta de lectura entre `agent` y `telegram_agent`, hoy aislados (Tipo: estructural). Lo decide Carlos; sin fecha.

