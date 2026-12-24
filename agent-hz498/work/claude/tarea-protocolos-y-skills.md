# Tarea: todo por protocolos, inventario de protocolos y una skill por protocolo

Chat: «Cerebro de Zerebro - Protocolos y documentación en Z4 · 4f7acbde», https://claude.ai/code/session_01RiKWLkqPyuUu6L3Q5cDTTJ (`claude --resume 4f7acbde-6c41-5b12-8b80-4dab0a4e652e`). Fichero creado el 24-dic-2026, 15:50, tras la primera compactación. Último «Qué necesito de ti»: **[6]**.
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

## Espera a Carlos ([6])
1. OK al diff de `z4-incidente` (texto en `~/work/agent-hz498/20261224-protocolos/z4-incidente-propuesta.md`).
2. Choque 1: el protocolo de malware manda borrar todo antes de restaurar y no pide guardar pruebas; la skill, pruebas primero. Propuesto: manda la skill y se añade ese paso al protocolo, como sugerencia.
3. Choque 2: el protocolo de PR dice reiniciar los contenedores («Solo con eso vale»); `work/CLAUDE.md`, «Nada de reinicios… como arreglo». Propuesto: lo decide Carlos o el equipo, mirando antes los registros, y añadir ese paso al protocolo.
4. Comentador en tres documentos para las skills siguientes: Atención y trato al cliente (`1htHEUM8…`), Canales de comunicación (`1GVDZiqe…`) y Notificaciones servicios contratados clientes (`1gzanKgm…`).

## Siguiente paso exacto
Con el OK a 1: Edit de `~/.claude/skills/z4-incidente/SKILL.md` con ese texto y `sync.sh`; con el OK a 2 y 3, las dos sugerencias en Drive. Después, `z4-servidor-nuevo` (enlazar el Protocolo de alta) y las demás en este orden: mantenimiento, z4stack y alta de servidor, staging, crear web. Para `z4-respuestas-clientes`, el protocolo está en [Comunicación y soporte a clientes](https://docs.google.com/document/d/1JV4l7dDvGST8ba8O27ZSAVF2CsZsBYEP0Cd9y2gxwRA/edit) (ya con acceso). Al cambiar una skill, poner al día la columna de skills de la hoja.

## Cuidado
- 4 títulos pueden llevar un secreto (BASH, Servicio técnico, EMAILS y Fidelización de clientes): ni abrirlos, ni mostrarlos, ni volcarlos.
