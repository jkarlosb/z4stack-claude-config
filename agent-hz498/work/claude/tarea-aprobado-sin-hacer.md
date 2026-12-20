# Tarea: Aprobado sin hacer - 4 cabos del 13 al 18-dic
- Chat: «Aprobado sin hacer - 4 cabos del 13 al 18-dic · 626fd4a4», https://claude.ai/code/session_01RiKWLk3qK5WKrjf19X2RfU, `claude --resume 626fd4a4-6ddb-5eb6-be99-e5a5cd8dc46b`
- Actualizado: 2026-12-20 20:2x. Último «Qué necesito de ti»: [1].

## Objetivo
Hacer (o volver a pedir el OK de) 4 cosas que Carlos aprobó y nadie hizo, halladas por la «revisión A» del 19-dic (pendientes → «Autorizar a Claude por Telegram con seguridad» → «19-dic, 04:03-04:19», punto (5)). Prioridades → «Lo que Carlos aprobó y no se hizo».

## Alcance y aprobado por Carlos
- (i) Snippet de nginx en la rama master de z4stack. OK en cd9d9408, qn3-3, 18-dic 22:02 («OK, pero eso se puede hacer con un simple git pull…»).
- (ii) Vigía de soporte@ «un asunto = una tarea» (C). OK del 17-dic 19:48 en la tarea `20261214-1452-z4-tareas-en-pausa` (6adfdf14): «3. OK». Plan C: el vigía apunta el asunto sin RE:/RV:/FW: y el remitente; otro correo o un aviso de «sin respuesta» del mismo asunto con tarea abierta va a esa tarea y no abre otra. La parte de Zentralita ya está (regla 5, «Tareas del mismo asunto»).
- (iii) Huellas de llaves en iap-hz512: búsqueda con root de las 4 huellas (akuario `JAF8…`, Maka `U0U2…`, Yago `fI0/…` y `O8gAAx…`) con `z4-huellas-llaves.sh --privadas`. OK del 14-dic 18:53 (e2bf2327, puntos 5-6: búsqueda del paso 4 y root de iap).
- (iv) Caducidad de los binlogs de MySQL en iap-hz512: plan del 13-dic 19:04 y 21:34 (392fb16c), paso 6 «binlogs con caducidad»; vía libre de las 23:20.

## Hecho
- (i) Cotejado (20-dic 20:1x): **ya estaba hecho**. z4studios-com-hz455 trabaja en la rama `master` del repo z4stackweb (mismo remoto que staging: `resources.z4studios.com:22922/git-server/repos/z4stackweb.git`), y Carlos subió el commit del snippet 0c30abb el 18-dic, 22:1x (`dfe454e..0c30abb master -> master`; después 46aa0e1 encima). La revisión A lo leyó en la lista de tandas («Llevarlo a la rama master de z4stack, junto con la unión de ramas»). La unión de ramas es otra cosa, estructural y ya apuntada (pendientes, bloque de IAP, punto 4). No comprobado contra el remoto: `agent` no puede leer `/home/git/repos` en resources ni el `.git` de hz455.

- (ii) **Hecho (20-dic, 20:2x):** commit df2cacf en claude-config («fix: vigía de soporte@, un asunto = una tarea»): agrupa por hilo y por asunto (sin RE:/RV:/FW:…, + dominio o dirección si es correo gratuito); tarea abierta **o en pausa** → `z4-tarea mensaje` (antes no veía las pausadas); «sin respuesta» a la tarea del correo; `mensaje` en `systemd-run --scope`. Prueba `z4-soporte-vigia-prueba.py` 33/33; seco con buzón real; instalado 20:20 (anterior en `~/.local/bin/z4-soporte-vigia.antes-20261220`), primera pasada real 20:20:41 rc 0. Falta: verlo con un correo urgente real que repita asunto.

- (iii) y (iv) **Hechos (20-dic, 20:27-20:29; root `root-iap 20261220-2026`, firmado por Carlos, qn1):** (iv) binlogs a 7 días (`binlog_expire_logs_seconds=604800` en el cnf + `SET GLOBAL`; antes 2592000; MySQL 8.4.0; sin `mysqld-auto.cnf`); copia `/root/z4-binlogs-20261220/`; commit local e039707 (akuario, sin push). (iii) ninguna de las 4 huellas; salida `huellas-iap-hz512.tsv` (`4090efd1…`).

## Estado: TAREA HECHA (20-dic, 20:3x)
- Queda fuera de esta tarea: el push de 493a4db y e039707 (pendientes → «Migración de IAP», punto 3) y ver el vigía con el primer correo urgente real que repita asunto (pendientes → «Tareas de Telegram en pausa»).
- Prioridades: el punto pasó a «Salido de la lista». Estado: línea en HECHO.

## Espera a Carlos
- Nada.

## Documentación en Drive
- (ii): [Agentes IA → Historial](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.k3begkzgohid), sugerencia, comprobado.
- (i): nada que documentar (ya estaba en z4stack → Historial del 18-dic).
- (iii) y (iv): [doc de iap-hz512 → Historial](https://docs.google.com/document/d/14BUy7s-da1uiTXetAY1Ij_fTndtd8YYmvxYl7L0JQkw/edit?tab=t.0#heading=h.983aq0ep4t9p), edición directa, comprobado.
