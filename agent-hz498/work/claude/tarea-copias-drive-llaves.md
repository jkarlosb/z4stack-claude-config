# Tarea: Copias en Drive - que ninguna web pueda leer ni borrar las de otras
- Chat: «Copias en Drive - Que ninguna web pueda leer ni borrar las de otras · 02db01a3», https://claude.ai/code/session_01RiKWLmGnTBnY6FRUSa5qRQ, id local `02db01a3-ad93-5f92-8ea9-307fcdd4a6c7` (`claude --resume 02db01a3-ad93-5f92-8ea9-307fcdd4a6c7`).
- Actualizado: 31-dic-2026, 15:16. Última lista: [4]. Última letra de bloque: L.
- Protocolo: no existe. Documento: [Backups](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.9u7dxcq0bjyk), «Diseño para más adelante: unidad de entrada». Skill: `z4-copia-drive` (solo subidas a mano).
- Pendientes: `pendientes-copias-de-las-webs-a-drive.md`; ligada a `pendientes-limpieza-y-rotacion-de-copias-en-drive-unidad.md`.

## Objetivo
Que ninguna web ni su servidor pueda leer ni borrar copias de otras, ni borrar las suyas ya subidas. Tipo: estructural; decide Carlos.

## El diseño de Carlos es la base (31-dic, 14:2x; antes, 27-dic)
«Cada server tenga una llave distinta, que solo abre una carpeta en la nube de los backups de una sola web y solo con capacidad de subir, no de borrar»; «un sistema que hace limpieza o rotación de todas las webs mediante una firma con mi huella, cada mes por ejemplo». En 4 reglas: (1) una llave por web; (2) solo abre su carpeta; (3) solo sube; (4) borrar, solo en la limpieza con su huella. Toda opción se compara contra estas 4 reglas.

## Cómo quiere trabajar (Carlos, 31-dic)
- «Solo lectura hasta que te dé el OK. No muestres ninguna llave ni pruebes a borrar nada en la unidad real.» En PR (hz492) no se entra. Piloto con web no VIP. Ninguna web sin copias durante el cambio.
- «Primero pensamos un plan a alto nivel y luego vamos ejecutando paso a paso cuando hayamos validado el plan. Necesito orden, no caos.» → un paso y una validación cada vez; nada de listas largas de preguntas.
- B2 tal como se explicó: «NO lo veo, además no me lo explicas de una forma fácil de entender».

## Aprobado por Carlos
- 31-dic, 14:2x: «1. Hecho, pero driveadmin como gestor de contenidos». Comprobado a las 14:35 en la unidad: `backups@` fuera; `driveadmin@`, Gestor de contenido; **`daniel@` sigue, como Colaborador (`writer`)**; único Administrador, `carlos@`.
- 31-dic, 15:13, respuestas a [3]: (1) «OK» a la regla del global (escrita, sección E). (2) daniel@: «Lo bajé a propósito, porque es una persona que podría volver cuando se necesite» (apuntado en hechos.md; no volver a proponer quitarla). (3) «Hecho, te paso captura. ok, opción a»: **plan de 6 pasos validado, camino a** (sus 4 reglas enteras en un almacén de ficheros).

## Hecho (solo lectura)
- 31-dic, 02:26: entregados los 5 puntos (bloques A-E). Salidas del inventario (solo metadatos): `~/work/agent-hz498/20261231-llaves-copias/`.
- Lo principal: `backups-automaticos@`, `mantenimientos@` y `backupsz4studios@gmail.com` son Gestor de contenido de toda la unidad. Misma llave de 2022 en todos los z4stack mirados; legible por cualquier usuario en pr-elcorreodelorinoco-hz442 (tres juegos) y staging-hz499.
- Auditoría del 31-dic, 14:3x (Fable):
  - «Propietario (heredado)» en IAM es, casi seguro, «legacy» (rol básico antiguo), dado directamente en el proyecto: la columna «Herencia» sale vacía en esas filas. La entrada del 19-dic decía «de la organización o carpeta». Se confirma si el lápiz deja quitar el rol.
  - Captura de IAM: 14331/14331 y 12634/12634 «permisos excedidos» = las dos cuentas de servicio no han usado ninguno en el periodo observado (ejemplos de Google: 90 días). Quitarles el rol no debería afectar a las subidas; Google no lo dice con una frase literal.
  - Drive no tiene rol de «solo subir»: Colaborador no manda a la papelera, pero edita lo ya subido (Drive guarda la versión anterior 30 días o 100 versiones).
  - Akeeba: en Drive solo OAuth de una cuenta de persona; en Google Cloud Storage sí admite cuenta de servicio, pero su documentación pide «Storage Object Admin»; en B2, llave «Read and Write». Que suba con una llave de solo crear: sin probar.
  - Google Cloud Storage, `objectCreator`: «Does not give permission to view, delete, or overwrite objects». Precio (región por defecto, sin confirmar la europea): Standard ≈0,020 $/GiB/mes, Nearline ≈0,010 (mínimo 30 días); salida 0,12 $/GiB. B2: 6,95 $/TB/mes, región de Ámsterdam.
- Error apuntado en `errores.md` (31-dic): diseño de Carlos tratado como una opción más. Regla escrita en el global (E) con su OK.

## Plan validado (Carlos, 31-dic, 15:13; camino a)
Paso 1 IAM (quitar roles del proyecto). Paso 2 Drive (bajar a Colaborador, quitar daniel@) y cerrar permisos de las llaves. Paso 3 prueba con datos falsos: ¿suben z4stack y Akeeba con una llave de solo subir? Paso 4 piloto swaspain.com. Paso 5 resto, VIP al final, PR con Carlos delante. Paso 6 limpieza con su huella y anular la llave de 2022. Limpieza de Drive antes de marzo, aparte.

## Dónde estamos
- **Paso 1: hecho por Carlos; falta cerrarlo.** En IAM solo queda carlos.b@ (su captura). Cierre: ver en Drive la tanda de las 16:30 de z4stack (5 carpetas reciben `db.dump-…` cada 4 h: 08:30, 12:30, 16:30; entre ellas z4studios.com, id `1KHYnDSEBkmgK5vF6l66E8jF7ekYr4ZMp`). Consulta: ficheros de la unidad `0AMoxp1D20YyiUk9PVA` creados después de las 15:25Z por `backups-automaticos@`. Indicio: a las 15:12 entró un `db.dump-20261231-151119.tgz` de esa cuenta. Si a las 16:45 no hay tanda: avisar a Carlos y devolver el rol (Otorgar acceso → la dirección → Básico → Propietario). No hay aviso programado (no puede despertar este chat): lo comprueba Claude cuando Carlos escriba después de las 16:40.
- Al cerrar el Paso 1: documentarlo en Drive (Backups, sugerencia; enlace desde Documentación interna → Google Workspace → Historial).
- **Paso 2, siguiente (sin empezar, pedir validación):** antes, leer en solo lectura `do-backup.sh` para confirmar que a z4stack le basta Colaborador (crear ficheros y carpetas; ni mover ni borrar). Orden: mantenimientos@ → backups-automaticos@ (justo después de una tanda) → backupsz4studios@ (12 webs a la vez, Corner Salud entre ellas: probar antes con una copia a mano en swaspain.com) → cerrar ficheros de llaves (firmas de root).

## Espera a Carlos ([4])
1 (K) escribir «comprueba» en este chat después de las 16:40, para cerrar el Paso 1. Las preguntas 4 a 9 de [2] siguen dentro de los pasos 2 a 4.

## Aparcado
- Encontrado de paso (metadatos, sin abrir): tres `service-account.json` de GA4/GSC en 644 en resources-hz458; `.env` en 664 en pr-blogelcerebrodeaparicio-hz438 y pr-diazaparicio-hz441.
- La unidad se llena hacia mediados de marzo de 2027 (~11 de 12 TB, ~430 GB/mes).
