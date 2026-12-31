# Tarea: Copias en Drive - que ninguna web pueda leer ni borrar las de otras
- Chat: «Copias en Drive - Que ninguna web pueda leer ni borrar las de otras · 02db01a3», https://claude.ai/code/session_01RiKWLmGnTBnY6FRUSa5qRQ, id local `02db01a3-ad93-5f92-8ea9-307fcdd4a6c7` (`claude --resume 02db01a3-ad93-5f92-8ea9-307fcdd4a6c7`).
- Actualizado: 31-dic-2026, 18:11. Última lista: [6]. Última letra de bloque: O.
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
- **Paso 1: CERRADO (31-dic, 17:57).** La tanda de las 16:30 entró con backups-automaticos@ sin rol en el proyecto: prnoticias.com, internationalacademicprograms.es, smarttvnoticias.com, z4studios.com y dolibarr.z4st.com, tamaños como los de las 12:30. No cubre descifrar ni restaurar, ni una subida a mano con mantenimientos@. La cuenta claudina-lector-docs@ (mismo proyecto) sigue leyendo Docs (probado a las 18:0x).
- **Documentado en Drive (sugerencia, 18:0x):** [Backups → «Llaves de las copias: una llave por web que solo sube»](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.6amtna9kdhgf), con plan, lo hecho, cómo deshacer e inventario. Texto en `~/work/agent-hz498/20261231-llaves-copias/entrada-backups-20261231.md`. **Sin hacer:** línea con enlace en Documentación interna - Proyecto Z4 → Google Workspace → Historial (documento de 53 MB, `1A-Np1akjACPA6vIFTJoDBzDkJKTp4F9HvIZf0EvIqy8`; se escribe con la cuenta de servicio): hacerla al cerrar el Paso 2, con los dos pasos. Recordar a Carlos actualizar el índice de Backups.
- **Paso 2: validado por Carlos (31-dic, 18:06: «1. Hecho»).** Partes:
  - (a) HECHA y comprobada (18:06): `mantenimientos@` es Colaborador (`writer`) en «Backups webs». Sin probar con una subida a mano.
  - (b) PARADA por un hallazgo (31-dic, 18:11; leído con `agent`, sin root): `do-backup.sh` (huella `032e9389…`, igual en staging-hz499, z4studios-com-hz455 y pr-elcorreodelorinoco-hz442; en iap-hz512 `agent` no lo lee) **sí borra en Drive**. Con subida a Drive, el destino es el montaje (`BACKUPS_PATH_DESTINY="/remote/backups/mount/$Z4_DOMAIN"`, l. 35): escribe allí el volcado **sin cifrar** (`gzip > $DUMP_PATH_GZ`, l. 146), después el cifrado, y borra el primero (`rm $DUMP_PATH_GZ`, l. 156). En la papelera de Drive hay un `db.dump-…​.gz` por tanda en prnoticias.com (790 MB; el más antiguo, del 1-dic 20:30: 30 días), IAP (200 MB), z4studios.com (42 MB) y Dolibarr (1,8 MB); 6 tandas al día (también 00:30 y 04:30). Smart TV, sin mirar. Estimado: 150-180 GB en la papelera.
    - Consecuencias: (1) **no bajar `backups-automaticos@` a Colaborador todavía**: el `rm` fallaría y el volcado sin cifrar se quedaría a la vista en la carpeta (sin probar; tabla de roles de Google). (2) Los volcados sin cifrar de 4 VIP están 30 días al alcance de todo miembro de la unidad y de todo servidor con la llave de 2022 (listar, comprobado como lectora; descargar, sin probar y no se prueba). (3) Con llave de solo subir (camino a) el guion tampoco valdría tal cual.
    - Documentado (sugerencia): [Backups → añadido del 31-dic](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.h8gek5bqxk6g).
    - Propuesta a Carlos ([6], pregunta 1): arreglar el guion para que el volcado sin cifrar se quede en el disco del servidor y a Drive solo suba el cifrado; probarlo fuera de producción (agent-hz498, skill `z4-probar-scripts`), enseñarle el diff y luego web a web (PR con él delante). Después, Colaborador. Papelera actual ([6], pregunta 2): recomendado no tocarla; se vacía sola a los 30 días del arreglo.
  - (c) `backupsz4studios@` (12 webs, Corner Salud entre ellas): antes, copia de prueba a mano en swaspain.com.
  - (d) cerrar los ficheros de las llaves (firmas de root: Orinoco, staging, iap-hz512).
  - Al cerrar el Paso 2: documentarlo en Backups (añadido a la entrada del 31-dic si es el mismo día; si no, entrada nueva) y la línea en Documentación interna → Google Workspace.

## Espera a Carlos ([6])
1 (bloque O): ¿OK a preparar y probar el arreglo del guion fuera de producción y enseñarle el diff? 2 (bloque O): papelera con volcados sin cifrar: a) dejarla (recomendado), b) la vacía él. 3: volver a Opus (`/model claude-opus-5-6`).
- Aviso del chat a85452be (31-dic): servidores, en `~/.claude/skills/z4-accesos-servidor/servidores.md`; edición directa, en `~/.claude/skills/z4-google-docs/edicion-directa.md`.

## Aparcado
- Para el paso 4 (ficha de smarttvnoticias.com, 31-dic): Claude ya tiene lectura en z4-smarttvnoticias-com-hz473, pero esa web está en camino de salir de su servidor (propuesta: estática). No sirve como piloto de z4stack; elegir otra web no VIP con z4stack. De las cinco que suben cada 4 h, son VIP PR, IAP, Dolibarr y z4studios.com.
- Encontrado de paso (metadatos, sin abrir): tres `service-account.json` de GA4/GSC en 644 en resources-hz458; `.env` en 664 en pr-blogelcerebrodeaparicio-hz438 y pr-diazaparicio-hz441.
- La unidad se llena hacia mediados de marzo de 2027 (~11 de 12 TB, ~430 GB/mes).
