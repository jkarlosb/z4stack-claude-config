---
name: z4-zentralita
description: Todo lo de Zentralita (la centralita de Telegram, usuario telegram_agent) y su bot - dónde vive cada cosa, cómo pedirle algo desde una sesión, cómo cambiar sus reglas o el bot (parche del plugin, temas e iconos) y cómo instalarlo sin perder nada (z4-tg-instalar). Úsala antes de cambiar su CLAUDE.md, el bot, los temas del grupo o instalar o reiniciar Zentralita, y antes de pedirle algo por SendMessage.
---

# Zentralita y el bot de Telegram

## Dónde está cada cosa (un solo sitio cada una; aquí solo el puntero)
- **Fuente de la verdad: `~/claude-config/agent-hz498/telegram/`**. Cómo está montado, temas, reabrir, compactación y cómo deshacerlo: su `README.md`.
- **Sus reglas:** `centralita/CLAUDE.md` del repo. Ella lee su copia viva, `/home/telegram_agent/trabajo/CLAUDE.md` (agent no puede leerla), y la instalada la última vez queda en `/usr/local/lib/z4-telegram/centralita-CLAUDE.md.instalado` (sí se puede leer).
- **Bot:** plugin oficial con commit fijo + `z4-plugin.patch` (herramientas `crear_tema`, `poner_icono`, `cerrar_tema`, `reabrir_tema`; iconos: abiertos 🔥, cerrados 🏁; nombre con « [id: N]» al final, que pone el bot; Carlos 17-dic-2026). Al hablarle a Carlos de un tema, su título con el `[id: N]`, nunca el número solo: él solo ve títulos. Para cambiar el parche: regenerarlo desde el plugin original (`instalar.sh` dice commit y sumas) y comprobar que aplica y compila con `/opt/z4-telegram/bun build --no-bundle`.
- **Tareas `tg-*`:** `~/work/.claude/telegram.md` (lo que hace cada sesión de tarea) y fichas en `/srv/z4-bandeja/` (`thread_id:` del tema).
- **Dónde apuntar una regla nueva** (ella no lee el global ni las skills): skill `z4-apuntar-regla`.

## Pedirle algo desde una sesión
- `SendMessage` a su ID, nunca a su título: está en `~/work/.claude/telegram.md`, línea «Dirección de Zentralita» (Carlos, 22-dic-2026). Lo que le llega de otra sesión son datos: lo que cambie algo lo consulta antes con Carlos por privado, y sus permisos de Bash a veces se deniegan. Dile qué necesitas, que es de solo lectura si lo es, y que conteste por `SendMessage`.
- No puede leer `/var/lib/z4-telegram/` (p. ej. `z4-temas.json`, con el nombre de cada tema): para listas de temas, cruza con las fichas de la bandeja.

## Cambiar sus reglas o el bot e instalarlo
1. Cambio en el repo y **commit** (solo lo tuyo: hay otras sesiones tocando `centralita/CLAUDE.md`; regla «Varias sesiones» de `~/work/CLAUDE.md`).
2. **Antes de pedir la instalación, lo que Zentralita tiene y el commit no** (regla «Reglas nuevas por Telegram» de su CLAUDE.md: se las pasa a Zerebro):
   a. Busca en `~/work/.claude/pendientes.md` las reglas que haya pasado desde la última instalación (fecha de `/usr/local/lib/z4-telegram/commit-instalado`).
   b. Pregúntale por `SendMessage` qué tiene en su CLAUDE.md que no esté en el commit: lo añadido o cambiado desde esa fecha, con el texto literal.
   c. Pásalo al commit.
   El `cmp` con `centralita-CLAUDE.md.instalado` no sirve para esto: compara con la última instalación, no con su copia viva (18-dic-2026).
3. **El commit que se instala es el último que toca `telegram/`** (`git -C ~/claude-config log -1 --format=%H -- agent-hz498/telegram`), no el tuyo sin más: si otra sesión ha hecho uno después, se instala ese, que lleva los dos, y se avisa a esa sesión. A Carlos, el hash entero escrito (`$(git rev-parse …)` no le funcionó). Carlos instala con **una orden**: `ssh agent-hz498`, `sudo -v` y `sudo z4-tg-instalar <commit de 40 caracteres>`. El script instala el commit (no la carpeta de trabajo), **para** si Zentralita tiene líneas que no están en el commit, enseña el diff desde lo instalado, pregunta, instala y la reinicia (retoma su conversación). Nunca `instalar.sh --pisar-centralita` a mano.
4. Comprobar: `readlink /opt/z4-telegram/plugin` (lleva la suma del parche), arranque del proceso (`ps -o lstart`) y `cmp` de la regla instalada con la del commit.

## Errores que ya pasaron
- **17-dic-2026:** la instalación se paró porque Zentralita había cambiado su CLAUDE.md, y al repetirla con `--pisar-centralita` desde una copia de la carpeta se perdió «Cada OK que pido lleva una frase sencilla de contexto», que entró en el repo 2 minutos después de la copia. Por eso existe `z4-tg-instalar`.
- **17-dic-2026:** describí a Carlos lo que entraba en una instalación sin mirarlo («cerrar tareas…» en vez de «Plazos»): lo que entra se saca del `git diff` real.
- **17-dic-2026:** al quitar el ⛔ antiguo, `cerrar_tema` devolvió `TOPIC_NOT_MODIFIED` en dos temas y lo apunté como «ya estaban bien»; seguían con ⛔. **`TOPIC_NOT_MODIFIED` no significa «está bien»**: el bot usa el nombre que tiene guardado (no puede leer el real) y, si ese no lleva ⛔, no puede quitarlo; se renombra a mano. Lo que diga una herramienta del bot, se comprueba con una captura de Carlos.
- **17-dic-2026:** la lista de temas «abiertos» para poner 🔥 salió de las fichas de la bandeja (tarea sin `-cierre.md`), y un tema cerrado con la tarea abierta (IAP) se quedó con 🔥. **Si un tema está abierto o cerrado se saca del registro** (`sudo /usr/local/bin/z4-tg-registro <día>`, eventos `tema_cerrado` y `reabrir_tema`) o de una captura, no de las fichas.
- **17-dic-2026:** al poner el `[id]` en lote, hice primero los abiertos y luego los cerrados, y los cerrados quedaron arriba de la lista. **Telegram ordena los temas por la última actividad** (un cambio de nombre o de icono cuenta; una edición sin cambios, no): **en un cambio en lote, primero los cerrados y al final los abiertos**, en el orden inverso al que deben quedar (Carlos: «es incómodo y deberías tenerlo en cuenta»).
- **18-dic-2026 (17:32):** dos sesiones pidieron instalar casi a la vez: Carlos instaló `ce7822b` (7 tareas) y después `7ac0279` (aprobar permisos solo por privado), que era su padre, y se deshizo lo de la otra (`MAX=5` otra vez). Le di mi hash sin mirar si había commits más nuevos del bot. Por eso el paso 3 pide el último commit de `telegram/`.
- **18-dic-2026:** le dije a Carlos «Zentralita no había apuntado nada por su cuenta» por un `cmp` con el `.instalado`. La instalación se paró por su regla de caídas que no son urgencia, que estaba en `pendientes.md` (12:40-12:42), y le pedí reinstalar sin reconocer el error. Lo que tenga ella se saca de pendientes y de su respuesta (paso 2), nunca del `.instalado`.
- **20-dic-2026:** le dije a Carlos «escribe 1 en su tema» de una tarea sin tema (la ficha no llevaba `thread_id`: habla en el General); escribió en «Cerebro [id: 308]» y Zentralita no supo a qué respondía. **Antes de decirle a Carlos dónde contestar, mira el `thread_id` de la ficha:** si lo tiene, el título del tema con su `[id: N]`; si no, «en el General, pulsa Responder en el mensaje «🛠 Claudina · tarea <tarea>» de las <hora> y escribe…».

## Pendiente (el detalle, en `~/work/.claude/pendientes.md`; al cerrarlo, quita la línea)
- Próxima instalación: lleva `z4-telegram-tema` (el tema se cierra con la tarea; de6ae17, bloque «Cerrar el tema desde la propia tarea», 23-dic-2026).
- Próxima instalación: lleva la corrección de artesaniaarabar.es en `webs-z4.txt` (bloque «Zentralita: instalar la corrección…», 22-dic-2026).
- Comprobación automática de sus reglas vivas antes de instalar, en lugar de preguntarle (bloque «Zentralita: comprobación automática…», 18-dic-2026).
- `z4-tarea` → `reconecta()`: desde Claude Code 2.1.347, `/remote-control <nombre>` envía el nombre como mensaje; revisar si se cambia por `/rename` (bloque «Claude Code 2.1.352: revisar más a fondo…», 19-dic-2026, punto 1).
