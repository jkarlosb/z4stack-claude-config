# Tarea: Aprobado sin hacer - 4 cabos del 13 al 18-dic
- Chat: «Aprobado sin hacer - 4 cabos del 13 al 18-dic · 626fd4a4», https://claude.ai/code/session_01RiKWLk3qK5WKrjf19X2RfU, `claude --resume 626fd4a4-6ddb-5eb6-be99-e5a5cd8dc46b`
- Actualizado: 2026-12-20 20:16. Último «Qué necesito de ti»: ninguno aún.

## Objetivo
Hacer (o volver a pedir el OK de) 4 cosas que Carlos aprobó y nadie hizo, halladas por la «revisión A» del 19-dic (pendientes → «Autorizar a Claude por Telegram con seguridad» → «19-dic, 04:03-04:19», punto (5)). Prioridades → «Lo que Carlos aprobó y no se hizo».

## Alcance y aprobado por Carlos
- (i) Snippet de nginx en la rama master de z4stack. OK en cd9d9408, qn3-3, 18-dic 22:02 («OK, pero eso se puede hacer con un simple git pull…»).
- (ii) Vigía de soporte@ «un asunto = una tarea» (C). OK del 17-dic 19:48 en la tarea `20261214-1452-z4-tareas-en-pausa` (6adfdf14): «3. OK». Plan C: el vigía apunta el asunto sin RE:/RV:/FW: y el remitente; otro correo o un aviso de «sin respuesta» del mismo asunto con tarea abierta va a esa tarea y no abre otra. La parte de Zentralita ya está (regla 5, «Tareas del mismo asunto»).
- (iii) Huellas de llaves en iap-hz512: búsqueda con root de las 4 huellas (akuario `JAF8…`, Maka `U0U2…`, Yago `fI0/…` y `O8gAAx…`) con `z4-huellas-llaves.sh --privadas`. OK del 14-dic 18:53 (e2bf2327, puntos 5-6: búsqueda del paso 4 y root de iap).
- (iv) Caducidad de los binlogs de MySQL en iap-hz512: plan del 13-dic 19:04 y 21:34 (392fb16c), paso 6 «binlogs con caducidad»; vía libre de las 23:20.

## Hecho
- (i) Cotejado (20-dic 20:1x): **ya estaba hecho**. z4studios-com-hz455 trabaja en la rama `master` del repo z4stackweb (mismo remoto que staging: `resources.z4studios.com:22922/git-server/repos/z4stackweb.git`), y Carlos subió el commit del snippet 0c30abb el 18-dic, 22:1x (`dfe454e..0c30abb master -> master`; después 46aa0e1 encima). La revisión A lo leyó en la lista de tandas («Llevarlo a la rama master de z4stack, junto con la unión de ramas»). La unión de ramas es otra cosa, estructural y ya apuntada (pendientes, bloque de IAP, punto 4). No comprobado contra el remoto: `agent` no puede leer `/home/git/repos` en resources ni el `.git` de hz455.

- (ii) **Hecho (20-dic, 20:2x):** commit 1f25014 en claude-config («fix: vigía de soporte@, un asunto = una tarea»): agrupa por hilo y por asunto (sin RE:/RV:/FW:…, + dominio o dirección si es correo gratuito); tarea abierta **o en pausa** → `z4-tarea mensaje` (antes no veía las pausadas); «sin respuesta» a la tarea del correo; `mensaje` en `systemd-run --scope`. Prueba `z4-soporte-vigia-prueba.py` 33/33; seco con buzón real; instalado 20:20 (anterior en `~/.local/bin/z4-soporte-vigia.antes-20261220`), primera pasada real 20:20:41 rc 0. Falta: verlo con un correo urgente real que repita asunto.

## Siguiente paso
- (iii)+(iv) con un solo root corto de iap-hz512: (iii) `ssh iap-hz512-root 'sudo -n bash -s -- --privadas SHA256:JAF8epCfi+G4DOPSpbUbI/KjUaFaMCn/ZHNyGlQiR3Y SHA256:U0U25skrNBkm8sKXt3Dz0jx3vy3srIEZovy4Fpp5CDk SHA256:fI0/fsD2UPmPotjExSbhIU4D79ZOrgEJPYSe3bsZ1Vc SHA256:O8gAAxPWoW/WQVbWI8Q3b/1orEfpTrocQB/AbqgjFMg' < ~/claude-config/agent-hz498/scripts/z4-huellas-llaves.sh` → `agent-hz498/20261214-incidente-holaducha/huellas-iap-hz512.tsv`; lo de Maka/Yago que salga se quita después con OK. (iv) lectura (versión, `@@binlog_expire_logs_seconds`, `data/mysqld-auto.cnf`, binlogs, línea del cnf, git), copia del cnf, `binlog_expire_logs_seconds = 604800` (7 días, como staging) en `config/mysql/conf.d/z4stack-mysql.cnf` + `SET GLOBAL` en caliente, commit local en la rama de IAP (push con 493a4db, regla L).
- Después: documentar en el doc de iap-hz512 (edición directa), pendientes, prioridades («Salido de la lista») y estado.

## Espera a Carlos
- Firma `root-iap` para (iii) y (iv) (pedida el 20-dic, 20:2x; qn1).

## Documentación en Drive
- (ii): [Agentes IA → Historial](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.k3begkzgohid), sugerencia, comprobado.
- (i): nada que documentar (ya estaba en z4stack → Historial del 18-dic).
