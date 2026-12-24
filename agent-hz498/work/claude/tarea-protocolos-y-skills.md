# Tarea: todo por protocolos, inventario de protocolos y una skill por protocolo

Chat: «Cerebro de Zerebro - Protocolos y documentación en Z4 · 4f7acbde», https://claude.ai/code/session_01RiKWLkqPyuUu6L3Q5cDTTJ (`claude --resume 4f7acbde-6c41-5b12-8b80-4dab0a4e652e`). Fichero creado el 24-dic-2026, 15:50, tras la primera compactación. Último «Qué necesito de ti»: **[7]**.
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

## Espera a Carlos ([7])
1. Compartir WEB & WORDPRESS. Manual para dummies como Comentador con `claudina-lector-docs@backups-automaticos-38732.iam.gserviceaccount.com`.
2. Instalar el hook (instalador `~/claude-config/agent-hz498/scripts/z4-instala-hook-sugerencias.sh`).
3. OK al diff de la viñeta «Señal» de `z4-google-docs`.
4. OK a quitar la contradicción de las pruebas en el global (sección D, «Incidente de seguridad») y en `z4-incidente` (viñeta «Hackeo» y descripción).

## Siguiente paso exacto
Con 1: `z4-gdocs-gigante.py 1v7gaZneZlku0c35Lw84PCWK_FJ7gHcMyfLpyr1OPUkk --titulos > titulos-wordpress-api.tsv`, repetir `apartados.py --con-dudosos` con ese TSV en vez de `titulos-wordpress-toc.tsv` y volver a pegar la pestaña «Apartados» (subir CSV, copiar la pestaña, `copyPaste` encima, borrar la temporal). Con 2: comprobar con un `read_doc` real que falle y cerrar la línea de `errores.md`; entrada en el Historial de agentes de IA. Después, `z4-servidor-nuevo` (enlazar el Protocolo de alta) y las demás en este orden: `z4-respuestas-clientes` (protocolo: [Comunicación y soporte a clientes](https://docs.google.com/document/d/1JV4l7dDvGST8ba8O27ZSAVF2CsZsBYEP0Cd9y2gxwRA/edit) y Atención y trato al cliente) y `z4-servicios-contratados` (Notificación de servicios contratados), mantenimiento, z4stack y alta de servidor, staging, crear web. Al cambiar una skill, poner al día la columna de skills de la hoja.

## Cuidado
- 4 títulos dudosos (BASH, Servicio técnico, EMAILS y Fidelización de clientes): en la hoja con OK de Carlos; no mostrarlos en el chat.
