---
name: z4-apuntar-regla
description: Decidir dónde se apunta una regla o instrucción nueva de Z4 (CLAUDE.md global, Zentralita, skill, work, servidor, telegram.md, hechos, pendientes o memoria) y enseñar el cambio con su diff y el porqué del sitio. Úsala siempre antes de escribir, mover o proponer una regla - cuando Carlos, Aida o Nuria digan «apunta que…», «a partir de ahora…», «es una regla», o cuando la regla sea idea tuya, también la medida que propones tras un error tuyo. También antes de contestar dónde está algo en el Cerebro de Zerebro, cómo me acuerdo de algo o si falta una regla, una skill o un hook.
---

# Antes de apuntar una regla
**Decido el sitio, enseño en una frase qué cambia, el diff y el porqué del sitio, y escribo la regla solo con el OK de Carlos**, la proponga quien la proponga (Carlos, Aida, Nuria o yo; global, D, 20-dic-2026). (Carlos, 17-dic-2026: «siempre tienes que reflexionar dónde apuntarlo… y decírmelo para que te dé el OK»; pedí el OK a una regla de Aida sin decir bien dónde iba. Del 19 al 20-dic-2026 se escribía sin esperar el OK.) La sección «Pendiente» de una skill no es una regla: se apunta sin OK.

0. **Antes de nada, el mapa:** `~/claude-config/scripts/z4-cerebro-donde.py <tema>` (y sus sinónimos). Dice dónde vive ya ese tema en todas las capas. La respuesta sale de su tabla. (26-dic-2026: dije cómo se recuerda documentar sin mirar los hooks, y `z4-hook-fichas` ya lo hacía.)
1. **Sitios, repásalos todos:**
   - CLAUDE.md global: lo leen todas las sesiones de Zerebro, también las `tg-*`, en cada mensaje. Solo lo que no tiene un momento claro que lo active.
   - Skill `z4-*`: lo que sí tiene un disparador claro. Es la opción por defecto: el global ya es demasiado largo (Carlos, 17-dic-2026).
   - CLAUDE.md de Zentralita (`claude-config/agent-hz498/telegram/centralita/`): ella no lee el global ni estas skills.
   - `work/CLAUDE.md` o el de un servidor; `work/.claude/telegram.md` (solo tareas de Telegram); hechos o pendientes; la memoria.
2. **Si el sitio es el global (o el CLAUDE.md de un proyecto), antes de proponerlo, mide si ya está sobrecargado** (Carlos, 22-dic-2026: «que cada vez que metas algo en el global pienses primero si no está ya muy sobrecargado respecto a las guidelines que haya en cada momento»):
   - `wc -lm ~/.claude/CLAUDE.md` frente a lo que diga **ese día** la [guía de Anthropic](https://code.claude.com/docs/en/memory#write-effective-instructions): se lee, no se cita de memoria. El 22-dic-2026: menos de 200 líneas por fichero («Longer files consume more context and reduce adherence») y aviso a partir de 40.000 caracteres; el global tenía 260 líneas y 75.866.
   - Si se pasa: el texto va a una skill (una que ya exista, si encaja) y en el global queda, como mucho, una frase que la dispara. Si no tiene un disparador claro y de verdad hace falta en cada mensaje, entra igual, lo más corta posible, y lo digo.
   - Busca en el global qué dice ya sobre lo mismo y júntalo, para que el cambio no lo haga crecer. Sin perder nada: manda «Recortar o mover lo que ya está en las instrucciones» (global, sección P).
   - Al enseñar el diff, las cifras: líneas y caracteres, antes y después.
3. **Al enseñarla:** el diff, quién tiene que cumplirla (Zerebro, Zentralita o los dos), el sitio elegido y por qué no los otros que encajaban.
4. **Después:** `sync.sh` (sección P del global). Si es una skill, probar en una sesión nueva que se activa.
5. **Un cambio aprobado se aplica ya y se avisa a los chats abiertos** (Carlos, 29-dic-2026: «Hazlo ya y avisa a los chats abiertos, y hazlo asi siempre, tenemos que avanzar»). No se espera a que se cierren. `ListAgents` y `SendMessage` a los que les afecte: qué cambia, qué fichero leer y que lo apunten en su fichero de tarea, que es lo que se relee tras compactar; que no hagan nada más ni contesten.
