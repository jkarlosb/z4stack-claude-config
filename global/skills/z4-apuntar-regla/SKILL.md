---
name: z4-apuntar-regla
description: Decidir dónde se apunta una regla o instrucción nueva de Z4 (CLAUDE.md global, Zentralita, skill, work, servidor, telegram.md, hechos, pendientes o memoria) y enseñar el cambio con su diff y el porqué del sitio. Úsala siempre antes de escribir, mover o proponer una regla - cuando Carlos, Aida o Nuria digan «apunta que…», «a partir de ahora…», «es una regla», o cuando la regla sea idea tuya.
---

# Antes de apuntar una regla
**Decido el sitio, enseño en una frase qué cambia, el diff y el porqué del sitio, y escribo la regla solo con el OK de Carlos**, la proponga quien la proponga (Carlos, Aida, Nuria o yo; global, D, 20-dic-2026). (Carlos, 17-dic-2026: «siempre tienes que reflexionar dónde apuntarlo… y decírmelo para que te dé el OK»; pedí el OK a una regla de Aida sin decir bien dónde iba. Del 19 al 20-dic-2026 se escribía sin esperar el OK.) La sección «Pendiente» de una skill no es una regla: se apunta sin OK.

1. **Sitios, repásalos todos:**
   - CLAUDE.md global: lo leen todas las sesiones de Zerebro, también las `tg-*`, en cada mensaje. Solo lo que no tiene un momento claro que lo active.
   - Skill `z4-*`: lo que sí tiene un disparador claro. Es la opción por defecto: el global ya es demasiado largo (Carlos, 17-dic-2026).
   - CLAUDE.md de Zentralita (`claude-config/agent-hz498/telegram/centralita/`): ella no lee el global ni estas skills.
   - `work/CLAUDE.md` o el de un servidor; `work/.claude/telegram.md` (solo tareas de Telegram); hechos o pendientes; la memoria.
2. **Al enseñarla:** el diff, quién tiene que cumplirla (Zerebro, Zentralita o los dos), el sitio elegido y por qué no los otros que encajaban.
3. **Después:** `sync.sh` (sección P del global). Si es una skill, probar en una sesión nueva que se activa.
