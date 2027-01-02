# Tarea: partir `pendientes.md` en un fichero por tarea y un índice corto

Chat: «Partir pendientes.md - un fichero por tarea · c78a6551», https://claude.ai/code/session_01RiKWLjGAvo3SHXTq1X7xhS, `claude --resume c78a6551-ca92-4668-adc7-21d91b8fc47a` (abierto el 29-dic-2026, 18:14). Plan preparado en «Gestor de tareas pendientes», https://claude.ai/code/session_01RiKWLnC1Ed5UCLhzgm7pni.
Formato: leer ~/.claude/output-styles/z4-formato.md al retomar o tras compactar (2-ene: lista final como «Resume preguntas»; bloque acaba en «→ Punto N»). Última lista: [4]; última letra: D.

## Objetivo
Que cada chat lea y escriba solo su tarea. Encargo de Carlos (29-dic): «A ahora». **OK de Carlos el 29-dic ([21]): «1. ok, via libre reglas z4».** Nada movido todavía.
**Cambio de diseño, mismo mensaje, literal:** «con el reparto hecho priordiades.md y pendientes.md serían casi lo mismo. prioridades.md ya es un índice, con mi orden, el problema, el objetivo y dónde está el detalle. pendientes.md quedaría como una lista de títulos con su fichero. Dicho esto, reflexiona y toma la mejor decisión». **Decidido (Claude): un solo índice, `prioridades.md`.**
**Alcance de la vía libre:** este reparto, en agent-hz498. Sigue necesitando a Carlos: instalar `z4-pendientes` (root), el OK con diff a cada cambio de instrucciones (global, skills, CLAUDE.md) y cualquier borrado. Al terminar, resumen y dudas aplazadas.

## Medido el 29-dic
- `~/work/.claude/pendientes.md`: 688.547 caracteres, 83 bloques; 26 KB el 7-dic, 700 KB el 29-dic. 10 bloques suman el 52 %.
- 494 de los 920 commits de `claude-config` de 14 días lo tocan (54 %).
- Desde el 20-dic: 604 órdenes de terminal que lo leen, en 63 chats; con Read, solo 41 (ya se lee a trozos: no prometer ahorro de tokens).
- Ensayo en scratchpad: 82 ficheros más el índice (26.439 caracteres con los títulos enteros); al volver a unirlos, sha256 idéntico al original. Mediana, 3,3 KB; 6 ficheros siguen por encima de 25 KB (el mayor, 89 KB). Un nombre repetido («zentralita») y tres que no dicen nada («importante», «incidente», «revision»): nombres a mano.

## Diseño
- Ficheros planos `.claude/pendientes-<nombre>.md`, con el bloque tal cual (título incluido). No en subcarpeta: `sync.sh` y `z4_trozos.py` no suben subcarpetas de `.claude`.
- **`prioridades.md` = único índice.** El orden y los textos no se tocan; solo sus punteros «pendientes → «título»…» pasan a nombrar el fichero (`pendientes-<nombre>.md`), conservando el «→ «apartado»» de detrás. Un bloque sin punto propio en la lista se añade al final de su grupo o en «Salido de la lista».
- **`pendientes.md` = solo buzón:** 2 o 3 líneas (el índice es `prioridades.md`; una tarea nueva = fichero nuevo y su punto allí; para encontrar un bloque por su título, `grep -l '^## <título>' pendientes-*.md`) y, al final, «Desde Telegram», donde apunta Zentralita. Sin lista de títulos.
- Los punteros de otros sitios (28 en estado.md, y alguno en tarea-*.md, skills y fichas) siguen encontrándose por el título con ese `grep`; los de estado y tareas se pueden cambiar con el mismo script, los de skills van con el diff.
- Los `tarea-*.md`, igual que ahora. Los pendientes de cada servidor (5 ficheros, 67 KB), tampoco se tocan.

## Quién lo lee o escribe
| Qué | Cambio |
|---|---|
| `/usr/local/bin/z4-pendientes` (Zentralita: ver, buscar, apuntar; de root) | `buscar` tiene que mirar también `pendientes-*.md` (diciendo el fichero) y `ver`, sacar los títulos de ellos; `apuntar`, igual (al buzón). Lo instala Carlos con `z4-tg-instalar` (reinicia Zentralita) |
| `scripts/z4_trozos.py` (`sync.sh --pendientes`) | la expresión PENDIENTES solo acepta `pendientes.md`; ampliar y añadir prueba |
| `scripts/z4_prioridades.py` | comprobar que cada `pendientes-*.md` está nombrado en el índice, que cada fichero nombrado existe y que en el buzón no hay más bloque que «Desde Telegram» |
| `~/.local/bin/z4-cerebro-aviso` | mide tamaño y fechas de cada bloque: tiene que leer los ficheros nuevos |
| `sync.sh` (copia), `z4-cerebro-donde.py`, `z4-hook-horas`, `z4-tarea-fichero` | nada: ya cogen `.claude/*.md`, o solo `tarea-*.md` |
| Instrucciones que mandan hacer grep en `pendientes.md` (global P, `z4-relevo`, `z4-sem`, `z4-zentralita`) | pasar a `pendientes*.md`, y «una petición nueva → fichero nuevo y su punto en prioridades», con diff y OK de Carlos |

## Pasos
1. Preparar en el repo los 4 cambios de script (que valgan con el formato viejo y el nuevo) y `z4-pendientes-partir.py` (partir, unir, comprobar), con pruebas.
2. Instalar: `z4-cerebro-aviso`, yo; `z4-pendientes`, Carlos (una orden). El commit de `telegram/` lleva además 4 líneas del CLAUDE.md de Zentralita que ya estaban en el repo sin instalar: seguir la skill `z4-zentralita`.
3. Piloto con 3 bloques: subir con `--pendientes`, buscar y apuntar con `z4-pendientes`, `z4_prioridades.py` y `z4-cerebro-aviso --simula`.
4. El resto, sin ningún chat trabajando y sin trozos de pendientes por subir (el 29-dic queda 1 de Telegram, del 22-dic: 70260769). Copia con sha256, partir, unir en una carpeta de prueba y comparar; si no es idéntico, parar. Un solo commit.
5. Avisar a los chats abiertos. Diff de las instrucciones a Carlos. Documentar en Agentes IA (sugerencia).
6. Una semana después, volver a medir: bloques sueltos en el buzón, ficheros sin punto en la lista y tamaño de los mayores.

## Hecho (chat c78a6551)
- **Paso 1, hecho (29-dic, 18:1x-18:2x):** 5 commits en `claude-config`: `z4_trozos.py` (`--pendientes` acepta `pendientes-<nombre>.md` y no sube borrados; 60/60 pruebas, las nuevas fallan con la versión vieja), `z4_prioridades.py`, `z4-cerebro-aviso`, `z4-pendientes` y `z4-pendientes-partir.py` (+ `-prueba.sh`, 45/45, dos veces; `-nombres.tsv`, 9 nombres a mano). Con el formato de hoy, prioridades, aviso y `z4-pendientes` dan lo mismo que antes (comparado con lo real).
- **Lector que el plan no tenía:** `z4-claude-version-vigia` (manda leer `pendientes.md`): pasa a `prioridades.md` y `pendientes*.md`.
- **Visto al ensayar:** 22 bloques no tienen en `prioridades.md` un puntero «pendientes → «título»» (se nombran de otras formas): sus punteros van a mano en el paso 4, en el mismo commit. Hay dos apartados «Desde Telegram»: los dos se quedan en el buzón.
- **Paso 2 (29-dic, 18:2x):** subido en `claude-config` («feat: scripts para partir pendientes.md…», 1d747d2). Instalados por mí en `~/.local/bin`, con copia `*.antes-20261229`: `z4-cerebro-aviso` (misma salida `--simula` que antes) y `z4-claude-version-vigia`. Zentralita, preguntada por SendMessage: sus reglas del 23 y 24-dic ya están en el commit. Carlos instaló `6e48e52` (29-dic, 20:00). Comprobado: `commit-instalado`, regla instalada = la del commit, `cmp` de `z4-pendientes`, Zentralita arrancada a las 20:00:45; ella confirma por SendMessage que retomó su conversación, tiene las reglas nuevas y no echa nada en falta.
- **Paso 3, piloto (20:02):** 3 bloques; prioridades, `comprobar`, `z4-pendientes` y aviso, bien. Subido (fe7a2e5).
- **Paso 4 (20:03-20:06):** con todos los chats parados (ListAgents). Copia en scratchpad `antes-paso4-200323`; `partir --buzon`: 78 bloques, `unir` da el original (sha256 d00b1499). 81 `pendientes-*.md`; `pendientes.md` = buzón (14 KB). Punteros a mano: 15 cambiados y 7 puntos nuevos («punto añadido el 29-dic al partir pendientes»). OK de Carlos (29-dic, «2. OK») a global P, `z4-relevo`, `z4-sem` y `z4-zentralita` 2a; aplicados junto a las «Pendiente» de `z4-zentralita` y `z4-webs-prioridad`. Todo en un commit (55406d9). Sin subir, por mezclarse con otro chat: dos trozos de `estado.md` (punteros y mi línea).
- **Paso 5 (20:06):** avisados por SendMessage los 5 chats abiertos y Zentralita. Documentado en [Agentes IA](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.bxu1vdbcgaaf) (sugerencia, 20:10).
- **29-dic, 20:14 (OK de Carlos, qn2 punto 3):** `z4-cerebro-aviso` mide los 40 KB por fichero (e405ea1; batería 46/46 dos veces; instalado, copia `.antes-20261229-2014`). Resto de instrucciones que nombraban `pendientes.md` (global N, O, P; `work/CLAUDE.md` Respaldo; `z4-relevo` 3, 19, 35, 36; `z4-google-docs` 11, 27, 31; `z4-webs-prioridad` 30): aplicadas con OK de Carlos (qn3) y subidas (0db9f74). Solo queda el paso 6: aviso por Telegram el 5-ene-2027 a las 10:15 en el General (`z4-aviso-programado`, `medir-pendientes-20270105`; OK de Carlos, qn4).

## Reglas nuevas que tocan esta tarea
- 30-dic-2026, 15:20 (aviso del chat «Mapa Z4 con Claude»): global D «Ahorrarle tiempo a Carlos, no al revés». En el paso 6, lo que falte lo hago yo o propongo el medio con su coste.
- 2-ene-2027, 16:44 (aviso del chat «Zerebro autónomo · a182c952»): global A «Consigliere crítico» (antes de ejecutar una idea de Carlos, decirle lo débil, con dato, y qué haría yo; sin inventar pegas) y `z4-google-docs` «cuatro piezas» (H1 del tema, protocolo, historial e Índice, enlazados en los dos sentidos). Paso 6: recomendar con lo débil del reparto, si lo hay.

## Vuelta atrás
`z4-pendientes-partir.py unir`: rehace `pendientes.md` con lo que se haya escrito después, en el orden de una lista que guarda `partir`, y devuelve los punteros antiguos a `prioridades.md`. No `git revert`: perdería lo escrito desde el reparto.

## Fuera de esta tarea
Limpiar los ficheros grandes y sacar los bloques cerrados (9 lo dicen en el título): aparte, uno a uno y con OK de Carlos para cada borrado. Asana para lo que espera a una persona (C de Carlos, después).
