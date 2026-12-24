# Tarea: todo por protocolos, inventario de protocolos y una skill por protocolo

Chat: «Cerebro de Zerebro - Protocolos y documentación en Z4 · 4f7acbde», https://claude.ai/code/session_01RiKWLkqPyuUu6L3Q5cDTTJ (`claude --resume 4f7acbde-6c41-5b12-8b80-4dab0a4e652e`). Fichero creado el 24-dic-2026, 15:50, tras la primera compactación. Último «Qué necesito de ti»: **[5]**.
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

## Espera a Carlos ([5])
1. OK a leer los 160 documentos que faltan con tres subagentes Haiku (esfuerzo bajo, unos 0,15 $).
2. Qué títulos van a la pestaña «Apartados», que ven Nuria y Aida: (a, recomendada) Tecnología, Marketing, Comercial y Operaciones sin RRHH; (b) todos. Sin respuesta, ninguno.
3. Comentador para `agent-claudina@` en tres archivos: EC parte 2 (PR, con el protocolo de caída), Protocolo Spam en foros y Dar de baja SEO.
4. OK a empezar las skills por `z4-incidente`.

## Siguiente paso exacto
Con el OK a 1: ids que faltan = 231 Docs del Índice − 13 ya leídos − 58 de `lote1.txt`; tres lotes; el mismo encargo del lote 1 (solo `read_doc`, 5 en paralelo, sin copiar contenido); recoger con `lote-titulos.py` y cuadrar pedidos, leídos y fallidos.
Con el OK a 4: leer enteros [Protocolo cuando se cae una web](https://docs.google.com/document/d/1tCzM7FHraIHLEZBk_nU9ja1sPu-1YxU4-Y04MkPwFSU/edit) y [Protocolo cuando encontramos malware](https://docs.google.com/document/d/1TIP1ZsET7Ei4Q1AejNP-KoauTRkoLRGuAM-ImMrpYVo/edit), con sus enlaces, y enseñar el diff antes de escribir.
Después: títulos de «WordPress, web & cía.» con Drive `read_file_content`; pestaña «Apartados» y «Léeme» al día; entrada nueva en el Historial de agentes de IA con el inventario definitivo; skills en este orden: `z4-incidente` y `z4-servidor-nuevo`, mantenimiento, z4stack y alta de servidor, staging, crear web.

## Cuidado
- 2 títulos del lote 1 pueden llevar un secreto (documentos BASH y Servicio técnico): ni abrirlos, ni mostrarlos, ni volcarlos.
- Falta releer en Drive la viñeta «Corrección (24-dic, 03:2x)» del Historial de agentes de IA.
