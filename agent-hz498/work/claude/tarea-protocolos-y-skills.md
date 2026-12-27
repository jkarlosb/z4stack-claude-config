# Tarea (HECHA, 27-dic-2026): todo por protocolos, inventario de protocolos y una skill por protocolo

Chat: «Cerebro de Zerebro - Protocolos y documentación en Z4 · 4f7acbde», https://claude.ai/code/session_01RiKWLkqPyuUu6L3Q5cDTTJ (`claude --resume 4f7acbde-6c41-5b12-8b80-4dab0a4e652e`). Fichero creado el 24-dic-2026, 15:50, tras la primera compactación. Último «Qué necesito de ti»: **[13]**.
Protocolo de Drive: no existe (son instrucciones de Claude). Skills: `z4-apuntar-regla` (antes de cada cambio de instrucciones) y `z4-google-docs`. Detalle con cifras y enlaces: `pendientes.md` → «Todo pasa por protocolos y todo queda registrado».

## Objetivo
Que en Z4 todo lo repetido, relevante o complejo se haga por su protocolo de Drive y quede registrado: regla arriba del global, inventario completo a la vista del equipo y una skill ligada a cada protocolo grande.

## Alcance
Dentro: regla, inventario (títulos del Índice y de dentro de los documentos), hoja del equipo, skills una a una. Fuera: el recorte del CLAUDE.md global, que va después y en otro chat con relevo; el protocolo del correo gratis de clientes (tarea `20261223-1648-z4-protocolo-correo-clientes`).

## Aprobado por Carlos
- 24-dic, ~02:5x: bloque ★ en el global (opción A), sugerencia en Cultura de empresa, inventario. «1. OK, A. 2. OK, hazlo 3. ok, sí». Recorte del global: «OK, despues».
- 24-dic, ~03:1x: inventario completo: «no siempre pone "protocolo", puede ser un "como hacer x"». Y no preguntarle el puesto en prioridades de la tarea en curso.
- 24-dic, ~03:3x: inventario «en un sheet de Google docs para que pueda verlo el equipo»; las 4 skills internas, exentas.
- 24-dic, ~15:3x: enlazar la hoja también desde el Manual operativo; subagente Haiku de prueba («Ok»). El chat sigue en Opus: Fable no hace falta.
- Cada cambio de texto en una skill necesita su OK, con el diff.

## Hecho
- Global: bloque ★ (615e0cd) y frase de las exentas (97fe4dc). Regla del puesto (7e51c68).
- Drive, como sugerencia: Cultura de empresa, Historial de agentes de IA (entrada del 24-dic, con la corrección de que el primer inventario estaba incompleto), Índice General y Manual operativo (enlace a la hoja).
- Hoja [Inventario de protocolos y skills - Z4 STUDIOS](https://docs.google.com/spreadsheets/d/1bzPEOU0bIadUcsjL8OA6Kz9I-fV2lH68G4QsWJfcxKs/edit): «Léeme» e «Índice» (732 filas).
- Lote 1 con Haiku: 54 de 58 documentos, 5.774 títulos, 4 min 30 s, 0,05 $ (tokens finales: 0,21 M escritura de caché, 1,89 M lectura, 10.492 salida). Material en `~/work/agent-hz498/20261224-protocolos/`.

- 24-dic, 16:05: OK de Carlos a [5] («1. OK 2. Todos 3. OK, el de dar baja SEO no lo necesitas, si dudas de algo, me preguntas y te digo yo 4. OK»). Leídos los tres lotes que faltaban con Haiku: de 231 documentos, 159 leídos y 72 sin acceso (Estrategia, RRHH, Administración, Comercial). Pestaña «Apartados» en la hoja (17.348 títulos, 3.868 con pinta de procedimiento, 4 fuera por posible clave) y «Léeme» al día. Coste total de los cuatro lotes, 0,19 $. Entrada nueva en el Historial de agentes de IA, como sugerencia.
- Leídos enteros los protocolos de caída y de malware, y el apartado de urgencia de PR (Carlos dio acceso a EC parte 2 y a Spam en foros).

- 24-dic, 16:49, respuestas a [6]: (1) los 4 títulos dudosos, «Puedes ponerlos, no pasa nada»: puestos. (2) «OK» al texto de `z4-incidente`: escrito. (3) «Guardar pruebas o no, dependerá de lo que ocupen y la importancia de ese momento y web. Así que esa decisión pasa por mí, me preguntas»: en la skill, punto 2. (4) reinicio en PR: «que esa decisión pase por mí la próxima vez… en ese momento veré si cambiar protocolo o no, escríbelo para que al pasar por ahí me lo recuerdes»: en la skill, punto 3. Los protocolos de Drive no se tocan. (5) acceso a los tres documentos: leídos; hoja con 162 de 231 documentos y 17.358 títulos.
- Error de hoy (`errores.md`): manual de WordPress leído por la exportación en vez de con la cuenta de servicio. Hecho `~/claude-config/scripts/z4-gdocs-gigante.py`; hook `z4-hook-sugerencias` ampliado y probado, sin instalar.
- 24-dic, 16:52: añadido en el Historial de agentes de IA (sugerencia) y skill `z4-incidente` puesta en la pestaña «Índice» de la hoja (3 filas). En «Apartados» sigue saliendo «existe, no lo enlaza»: se arregla al recargarla con el manual de WordPress. Todo subido (d270e10).

- 24-dic, 17:09, respuestas a [7]: manual de WordPress compartido, hook instalado, «Ok» a la viñeta de `z4-google-docs` (escrita). Hook comprobado con dos lecturas fallidas reales (sale dos veces, una por evento: se deja). Hoja recargada con el manual entero: 17.356 títulos, 3.868 con pinta de procedimiento. Historial de agentes de IA al día.
- Leído entero el Protocolo de alta de servidores para `z4-servidor-nuevo`.

- 24-dic, 17:17: «1. OK 2. OK» a [8]. Escritos los textos del global, `z4-incidente` y `z4-servidor-nuevo` (9df34c7); hoja e Historial de agentes de IA al día.
- Leídos enteros Comunicación y soporte a clientes (103.000 caracteres) y Atención y trato con el cliente, no los documentos que enlazan.

- 24-dic, 17:26, respuestas a [9]: (1) «OK»: escrito el apartado en `z4-respuestas-clientes`; hoja al día (3 filas de «Índice»). (2) Causa al cliente: «lo que más convenga a la reputación de Z4»: si la culpa es de un tercero, se dice, genérico; si no, «solo algo genérico… a poder ser algo que no nos haga responsables, pero nunca nos echamos la culpa ni nos pillamos los dedos ni damos explicaciones de más». (3) Segundo «lo miro y te digo»: «que lo decida Aida (o project manager del cliente, o quien lleva la comunicación), cuando ocurra. Le das las dos opciones en ese momento. Pon eso en el protocolo». (4) Firma de soporte: en decisión; «cuando lo necesites, debes preguntar a Aida y Nuria… pero no les molestes ahora».
- Dos notas en Comunicación y soporte a clientes, como sugerencia: causa (antes de «Si el cliente nos avisa de que hay un problema en la web pero ya está funcionando») y segundo lmytd (al final de «Normas para dar lmytd»).

- 25-dic, 05:34: «1. OK 2. OK» a [10]. Escritas las tres frases en `z4-respuestas-clientes` y el enlace en `z4-servicios-contratados` (b323ab7); apartado nuevo en Notificación de servicios contratados y entrada del 25-dic en el Historial de agentes de IA, como sugerencia; hoja al día (F252).
- Leídos: Mantenimiento web en z4stack, entero; del general anterior, todo menos Akeeba, stack, host y mantenimiento automático; del de Maka, todo menos el apartado de PR. No sus enlaces.

- 25-dic, 05:39: «1. OK» a [11] (escribió también «2.» vacío; preguntado en [12]). Creada la skill `z4-mantenimiento-web`, hoja al día (F289-F291 y F293) y frase en la entrada del 25-dic del Historial de agentes de IA.

- 25-dic, 05:40: leídos en z4stack «Cómo actualizar z4stack» y el deployment (Opción 1 entera, Opción 2 a medias) y en Migraciones web los apartados de crear y actualizar un staging. No sus enlaces. Conclusión: z4stack no necesita skill propia; montar uno siempre es para un staging, una migración o una web nueva.

- 25-dic, 05:50, respuestas a [12]: el «2.» vacío fue un error; «Ok» a `z4-staging`, creada; hoja y CSV al día (F352 y F458) y frase en la entrada del 25-dic del Historial. Sobre `docker system prune`: ninguna nota en Migraciones web; «cuando pase eso y haya esa duda/contradicción se me pregunte y en ese momento se me sugiera reflexionar para dejar apuntada la decisión en el protocolo. Ahora no puedo decidir, prefiero hacerlo con contexto en medio de un staging». Puesto en la skill. Mientras tanto sigue el «Nunca» de `work/CLAUDE.md`.

- 25-dic, 05:52: leídos en Ciclo de vida web (se abre con `read_doc`) preparar proyecto, CDN, servidor y stack, primer acceso, configuración, copias, revisión, comprobaciones finales, WPO, seguridad y antes de poner online; a medias dominios y dar acceso; sin leer cuentas de email, tienda, multiidioma, menús del back office y lo antiguo. En z4stack, la Opción 2 entera. No sus enlaces.

- 27-dic, 21:28, respuestas a [13]: «1. OK» y «2. A» (contraseñas: nunca en un correo, siempre por sheet cifrado; las plantillas no se tocan). Creada `z4-web-nueva`; hoja y CSV al día («Índice» F277 y F352; «Apartados», columna de skills en 10 documentos, sin releer los títulos); `apartados.py` junta ahora todas las skills de un documento; entrada del 27-dic en el Historial de agentes de IA (sugerencia). **Tanda de skills terminada.**

## Espera a Carlos
Nada.

## Siguiente paso exacto
Tarea cerrada. Lo que queda es otra tarea, en un chat nuevo: medir cuántas tareas acaban sin documentar en Drive (`pendientes.md` → «Todo pasa por protocolos…», última línea). El recorte del global va en su propio chat, en el orden que dio Carlos el 27-dic (`prioridades.md` → «Mejoras a partir de MCP y «code mode»»).

## Cuidado
- 4 títulos dudosos (BASH, Servicio técnico, EMAILS y Fidelización de clientes): en la hoja con OK de Carlos; no mostrarlos en el chat.
