# Tarea: SSH poscuántico - Aviso de OpenSSH
- Chat: «SSH poscuántico - Aviso de OpenSSH · a85452be», https://claude.ai/code/session_01RiKWLk8UN33eZs6wWqCyQd, `claude --resume a85452be-bb6e-5afb-bed8-c625bd975d64`
- Actualizado: 2-ene-2027, 21:1x. Último «Qué necesito de ti»: [14]; última letra de bloque: BG. Protocolos: alta de servidores (D) y Respuesta ante hackeo.

## Objetivo
Saber si el aviso poscuántico de OpenSSH (scp -3 con pr-elcorreodelorinoco-hz442, 31-dic) importa a Z4 y si trabajamos bien con SSH.

## Alcance y aprobado por Carlos
- «Solo lectura: no cambies nada sin mi OK.» En SiteGround, parar al primer fallo. En PR (hz492) no entrar. Documentar el resultado.
- 31-dic, 02:0x: OK a dejar visible el aviso; OK al firewall con dudas (cómo entra él); OK a dejar el plan de llaves para 2027, con aviso por Telegram.

## Hecho
- Medida del 31-dic, 01:30: 8 servidores con lectura, sin fallos ni cambios. Con aviso: pr-elcorreodelorinoco-hz442, pr-blogelcerebrodeaparicio-hz438 y pr-diazaparicio-hz441. Los otros 5 y SiteGround, bien.
- Creadas fichas/.claude/diazaparicio.com.md y blog.elcerebrodeaparicio.com.md (las pedía el hook z4-ficha).

- Drive (sugerencias): Hardening → «Aviso post-quantum de OpenSSH» (`#heading=h.44vlgnb7afzm`), Protocolo de alta (A.4) y Agentes IA → «Las CA». Pendientes, prioridades (grupo 12) y estado, al día.

- Aviso de Telegram `plan-llaves-ssh-20270301` (1-mar-2027, 09:41). Entrada en HZ447 (Drive, sugerencia). Pendientes nuevos: `pendientes-hz447-y-servidores-que-sobran.md`.

## Respuestas de Carlos a la lista [3] (31-dic, ~02:20)
1 «a, preparalo todo» (alta en hypervisor-001-hz447 y apagar z4studios-com-hz460); 2 migrar las dos webs con vía libre (tarea propia); 3 Dolibarr VIP, pero una caída corta no es grave; 4 firewall solo si es muy seguro, y mudanza a agent-hz511 aplazada.

## Respuestas de Carlos a la lista [4] (31-dic, 02:3x)
1 alta hecha y firmada; 2 agent-hz511, para una web más importante, no esas dos; 3 OK a la regla de Dolibarr (escrita en el global); 4 Zecretario como segunda entrada, y Zecretario podría ir en agent-hz511; 5 certificados firmados (instalados y probados).

## Respuestas de Carlos a la lista [5] (31-dic, ~14:59)
1 OK, hecho a las 15:00 (hipervisor asegurado, VM 103 apagada); 2 copias sí, «cada mucho tiempo»; 3 altas hechas y firmadas, inventario hecho; 4 «¿Y si las ponemos estáticas? ¿eso cuesta dinero?»; 5 «a»: Zecretario en agent-hz511 y el VPS-2 nuevo para Corner Salud; 6 pide sacar los datos de servidores de work/CLAUDE.md a una skill o documento.

## Respuestas de Carlos a la lista [6] (31-dic, 17:47)
1 OK, mirando antes otras sesiones, y quiere saber quién, cómo y qué enlaces: HECHO; 2 OK: enviado (mensaje 1653); 3 vía libre para las dos estáticas; 4 captura del VPS-2, el número lo saco yo: hz514; 5 OK, git semanal, pide opinión; 6 la copia de 2025 da igual; 7 OK, con descripción que haga abrir la skill siempre: aplicado.

## Hecho con work/CLAUDE.md
De 13.325 a unos 6.400 caracteres; `servidores.md` y `edicion-directa.md` en sus skills; global, sección N. Antes: `~/work/agent-hz498/20261231-claude-md-servidores/*.antes`. Prueba en 5 sesiones nuevas: abre la skill al pedir entrar en un servidor o un alias; no la abrió al preguntar un dato con ssh prohibido.

## Respuestas de Carlos a la lista [8] (1-ene-2027, ~20:50)
1 OK: hook `z4-hook-copias` hecho, probado y documentado en Agentes IA (sugerencia); falta instalarlo. 2 firmado: bucle parado, iosxtreme completa y limpia (21:10), documentado en Red de foros y blogs.

## Espera a Carlos (lista [9])
1 (AK) instalar `z4-hook-copias`. 2 (AL) formulario de contacto de iosxtreme.com. 3 (AM) token de Cloudflare para smarttvnoticias.com. 4 y 5 (AN) firmas de 60 min (iosxtreme, staging, resources, foros) y dos carpetas en «Backups webs», para subir las copias. 6 (AN) OK al hook que obligue a leer `servidores.md` en la primera orden de SSH de un chat.

Lista [10] (1-ene): los mismos seis y 7 (AO) OK a que «Qué necesito de ti» salga siempre como «resume preguntas» (cambia «Cierre» en z4-formato.md y en su documento de Drive; idea de Carlos).

## Respuestas de Carlos a la lista [10] (2-ene-2027, ~16:47)
1 hook `z4-hook-copias` instalado (16:42); 2 «OK, a» (quitar el formulario de iosxtreme y enlazar al contacto de z4studios.com; antes, envío de prueba con él); 3 token de Cloudflare en tech@; 4 carpetas de Drive creadas; 5 cuatro firmas (caducaron a las 17:46); 6 OK al control de `servidores.md`; 7 OK al formato.

## Hecho el 2-ene
- Copias cifradas en Drive, bajadas y abiertas: iosxtreme.com, resources-hz458 y foros-hz470 (guion `z4-copia-cifrada.sh`; órdenes en `~/work/agent-hz498/20270102-copias-ordenes/`). Documentadas en Red de foros, Servidor resources, Agentes IA y Z4 Servers.
- Dos errores míos en `errores.md`: las copias antiguas de 2022 que dije que no existían, y las copias de las bajas dentro de la primera de foros.
- Controles ampliados `z4-hook-copias` y `z4-hook-fichas`, probados y sin instalar. Formato nuevo, aplicado y avisado a los chats.
- El token de Cloudflare abre 72 webs: no se usa hasta que Carlos lo limite.

## Espera a Carlos (lista [11])
1 (AR) limitar el token de Cloudflare. 2 (AP) borrar de Drive `ficheros.tgz.enc` de foros. 3 (AQ) guardar la clave de las copias en su gestor. 4 (AS) instalar los dos controles. 5 (AT) día para probar el formulario de z4studios.com. 6 (AT) quitar los tres correos de la página de contacto de iosxtreme. 7 (AU) dos líneas en la skill z4-copia-drive. 8 (AU) arreglo del aviso de fechas (`z4_fechas.py`; diff en el chat).

## Respuestas de Carlos a la lista [11] (2-ene-2027, ~20:45)
1 smarttvnoticias.com está en tech.team@; token anterior eliminado, pide otro enlace. 2 `ficheros.tgz.enc`: no puede borrarlo; «bórralo tú o dejalo, no es importante ni urgente». 3 clave guardada; pregunta por el título, por qué van cifradas y si z4stack cifra con una por web. 4 controles instalados (20:41, iguales al repo). 5 «Si funiona el enlace ok»: da 200, cerrado sin envío de prueba. 6, 7 y 8 OK: correos fuera (en el guion), skill `z4-copia-drive` y `z4_fechas.py`, hechos.

## Respuestas de Carlos a la lista [12] (2-ene-2027, ~20:55)
1 token creado y guardado. 2 OK a quitar el botón de correo de Javier (en el guion, probado).

## Respuestas de Carlos a la lista [13] (2-ene-2027, ~21:09)
1 firma root de smarttvnoticias, usada (solo leer; caduca a las 21:38); no dijo cuándo es el corte: lo pregunta el chat nuevo. Señaló que este chat mezclaba dos tareas: las dos webs, en su chat «smarttvnoticias e iosxtreme - Pasar a estáticas · 0512566c» (https://claude.ai/code/session_01RiKWLkB4P8VovXKELtPWrr). **Aquí ya no se tocan.**

## Espera a Carlos (lista [14])
1 (BF) instalar el control de una tarea por chat (`z4-aviso-contexto`, con `z4-instala-hooks-chat.sh`, carpeta `hooks-chat-20270102`).

## Siguiente paso
Comprobar el control en el primer mensaje tras instalarlo y cerrar su línea de `errores.md`. Con eso, esta tarea está terminada; lo que queda (copias automáticas de resources y foros, VM apagadas de HZ447, certificados) está en `pendientes-hz447-y-servidores-que-sobran.md` y va en chats propios.

## Reglas nuevas (2-ene-2027, aviso del chat «Zerebro autónomo · a182c952»)
- Global, sección A, «Consigliere crítico»: ante una idea, plan o decisión de Carlos, antes de ejecutarla, decirle lo débil con dato o argumento y qué haría yo; sin inventar críticas; decide él.
- Skill `z4-google-docs`, «Cómo documentar»: una idea o proceso nuevo son cuatro piezas enlazadas en los dos sentidos (H1 en el documento del tema, protocolo, historial e Índice General). Aplica al protocolo de «web a estática» cuando se escriba.
