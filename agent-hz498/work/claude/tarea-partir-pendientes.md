# Tarea: partir `pendientes.md` en un fichero por tarea y un índice corto

Chat: por abrir (plan preparado en «Gestor de tareas pendientes», https://claude.ai/code/session_01RiKWLnC1Ed5UCLhzgm7pni, el 29-dic-2026). Al abrirlo, poner aquí su título, enlace e id local.
Formato: leer ~/.claude/output-styles/z4-formato.md al retomar o tras compactar.

## Objetivo
Que cada chat lea y escriba solo su tarea. Encargo de Carlos (29-dic): «A ahora». **Estado: PLAN SIN OK. Nada movido.**

## Medido el 29-dic
- `~/work/.claude/pendientes.md`: 688.547 caracteres, 83 bloques; 26 KB el 7-dic, 700 KB el 29-dic. 10 bloques suman el 52 %.
- 494 de los 920 commits de `claude-config` de 14 días lo tocan (54 %).
- Desde el 20-dic: 604 órdenes de terminal que lo leen, en 63 chats; con Read, solo 41 (ya se lee a trozos: no prometer ahorro de tokens).
- Ensayo en scratchpad: 82 ficheros más el índice (26.439 caracteres con los títulos enteros); al volver a unirlos, sha256 idéntico al original. Mediana, 3,3 KB; 6 ficheros siguen por encima de 25 KB (el mayor, 89 KB). Un nombre repetido («zentralita») y tres que no dicen nada («importante», «incidente», «revision»): nombres a mano.

## Diseño
- Ficheros planos `.claude/pendientes-<nombre>.md`, con el bloque tal cual (título incluido). No en subcarpeta: `sync.sh` y `z4_trozos.py` no suben subcarpetas de `.claude`.
- `pendientes.md` = índice: el mismo título «## …» y debajo `→ pendientes-<nombre>.md`. Así siguen valiendo los punteros «pendientes → «título»» (72 en prioridades.md, 28 en estado.md, y en skills y fichas). «Desde Telegram» (el último bloque) se queda en el índice: es donde apunta Zentralita.
- `prioridades.md` y los `tarea-*.md`, igual que ahora. Los pendientes de cada servidor (5 ficheros, 67 KB), tampoco se tocan.

## Quién lo lee o escribe
| Qué | Cambio |
|---|---|
| `/usr/local/bin/z4-pendientes` (Zentralita: ver, buscar, apuntar; de root) | `buscar` y `ver` tienen que mirar también `pendientes-*.md`; `apuntar`, igual. Lo instala Carlos con `z4-tg-instalar` (reinicia Zentralita) |
| `scripts/z4_trozos.py` (`sync.sh --pendientes`) | la expresión PENDIENTES solo acepta `pendientes.md`; ampliar y añadir prueba |
| `scripts/z4_prioridades.py` | sigue valiendo (lee títulos); añadir: cada línea del índice con su fichero y al revés, y aviso si hay texto suelto en el índice |
| `~/.local/bin/z4-cerebro-aviso` | mide tamaño y fechas de cada bloque: tiene que leer los ficheros nuevos |
| `sync.sh` (copia), `z4-cerebro-donde.py`, `z4-hook-horas`, `z4-tarea-fichero` | nada: ya cogen `.claude/*.md`, o solo `tarea-*.md` |
| Instrucciones que mandan hacer grep en `pendientes.md` (global P, `z4-relevo`, `z4-sem`, `z4-zentralita`) | pasar a `pendientes*.md`, con diff y OK de Carlos |

## Pasos
1. Preparar en el repo los 4 cambios de script (que valgan con el formato viejo y el nuevo) y `z4-pendientes-partir.py` (partir, unir, comprobar), con pruebas.
2. Instalar: `z4-cerebro-aviso`, yo; `z4-pendientes`, Carlos (una orden). El commit de `telegram/` lleva además 4 líneas del CLAUDE.md de Zentralita que ya estaban en el repo sin instalar: seguir la skill `z4-zentralita`.
3. Piloto con 3 bloques: subir con `--pendientes`, buscar y apuntar con `z4-pendientes`, `z4_prioridades.py` y `z4-cerebro-aviso --simula`.
4. El resto, sin ningún chat trabajando y sin trozos de pendientes por subir (el 29-dic queda 1 de Telegram, del 22-dic: 70260769). Copia con sha256, partir, unir en una carpeta de prueba y comparar; si no es idéntico, parar. Un solo commit.
5. Avisar a los chats abiertos. Diff de las instrucciones a Carlos. Documentar en Agentes IA (sugerencia).
6. Una semana después, volver a medir: tamaño del índice y texto suelto en él.

## Vuelta atrás
`z4-pendientes-partir.py unir`: rehace `pendientes.md` en el orden del índice, con lo que se haya escrito después. No `git revert`: perdería lo escrito desde el reparto.

## Fuera de esta tarea
Limpiar los ficheros grandes y sacar los bloques cerrados (9 lo dicen en el título): aparte, uno a uno y con OK de Carlos para cada borrado. Asana para lo que espera a una persona (C de Carlos, después).
