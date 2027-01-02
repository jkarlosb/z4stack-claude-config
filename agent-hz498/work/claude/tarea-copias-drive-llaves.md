# Tarea: Copias en Drive - que ninguna web pueda leer ni borrar las de otras
- Chat: «Copias en Drive - Que ninguna web pueda leer ni borrar las de otras · 02db01a3», https://claude.ai/code/session_01RiKWLmGnTBnY6FRUSa5qRQ, id local `02db01a3-ad93-5f92-8ea9-307fcdd4a6c7` (`claude --resume 02db01a3-ad93-5f92-8ea9-307fcdd4a6c7`).
- Actualizado: 2-ene-2027, 21:0x. Última lista: [11]. Última letra de bloque: AC.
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
- 31-dic: en la unidad, `backups@` fuera; `driveadmin@`, Gestor de contenido; `daniel@`, Colaborador; único Administrador, `carlos@` (comprobado).
- 31-dic, 15:13, respuestas a [3]: (1) «OK» a la regla del global (escrita, sección E). (2) daniel@: «Lo bajé a propósito, porque es una persona que podría volver cuando se necesite» (apuntado en hechos.md; no volver a proponer quitarla). (3) «Hecho, te paso captura. ok, opción a»: **plan de 6 pasos validado, camino a** (sus 4 reglas enteras en un almacén de ficheros).

## Hecho (solo lectura)
- Inventario (solo metadatos): `~/work/agent-hz498/20261231-llaves-copias/`.
- Lo principal: `backups-automaticos@`, `mantenimientos@` y `backupsz4studios@gmail.com` son Gestor de contenido de toda la unidad. Misma llave de 2022 en todos los z4stack mirados; legible por cualquier usuario en pr-elcorreodelorinoco-hz442 (tres juegos) y staging-hz499.
- Auditoría del 31-dic, 14:3x (Fable):
  - Drive no tiene rol de «solo subir»: Colaborador no manda a la papelera, pero edita lo ya subido (Drive guarda la versión anterior 30 días o 100 versiones).
  - Akeeba: en Drive solo OAuth de una cuenta de persona; en Google Cloud Storage sí admite cuenta de servicio, pero su documentación pide «Storage Object Admin»; en B2, llave «Read and Write». Que suba con una llave de solo crear: sin probar.
  - Google Cloud Storage, `objectCreator`: «Does not give permission to view, delete, or overwrite objects». Precio (región por defecto, sin confirmar la europea): Standard ≈0,020 $/GiB/mes, Nearline ≈0,010 (mínimo 30 días); salida 0,12 $/GiB. B2: 6,95 $/TB/mes, región de Ámsterdam.

## Plan validado (Carlos, 31-dic, 15:13; camino a)
Paso 1 IAM (quitar roles del proyecto). Paso 2 Drive (bajar a Colaborador) y cerrar permisos de las llaves. Paso 3 prueba con datos falsos: ¿suben z4stack y Akeeba con una llave de solo subir? Paso 4 piloto swaspain.com. Paso 5 resto, VIP al final, PR con Carlos delante. Paso 6 limpieza con su huella y anular la llave de 2022; **antes, [Copias que nunca se borran](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.a3kf9sqt66hl)** (Carlos, 2-ene, vía chat 026a0a77; antes de borrar una, se le pregunta). Orinoco y equipate77: `tarea-limpieza-copias-drive.md`. Limpieza de Drive aparte, antes de marzo.

## Dónde estamos
- **Paso 1: CERRADO (31-dic, 17:57).** La tanda de las 16:30 entró con backups-automaticos@ sin rol en el proyecto (las 5 webs).
- **Documentado en Drive (sugerencia, 18:0x):** [Backups → «Llaves de las copias: una llave por web que solo sube»](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.6amtna9kdhgf), con plan, lo hecho, cómo deshacer e inventario. **Sin hacer:** línea con enlace en Documentación interna - Proyecto Z4 → Google Workspace → Historial (documento de 53 MB, `1A-Np1akjACPA6vIFTJoDBzDkJKTp4F9HvIZf0EvIqy8`; se escribe con la cuenta de servicio): hacerla al cerrar el Paso 2, con los dos pasos.
- **Paso 2: validado por Carlos (31-dic, 18:06: «1. Hecho»).** Partes:
  - (a) HECHA y comprobada (18:06): `mantenimientos@` es Colaborador (`writer`) en «Backups webs». Sin probar con una subida a mano.
  - (b) **Guion nuevo preparado y probado, sin instalar (1-ene-2027, 21:11).** Hallazgo del 31-dic: `do-backup.sh` (huella `032e9389…` en staging-hz499, z4studios-com-hz455 y pr-elcorreodelorinoco-hz442; iap-hz512 sin leer) deja el volcado sin cifrar 30 días en la papelera de Drive (PR, IAP, z4studios.com, Dolibarr) y escribe `tmp.sql` sin comprimir en el disco del servidor.
    - **Regla de Carlos (1-ene):** las copias grandes y las automáticas no ocupan disco del servidor, solo de Drive; «el resto con sentido común». En la skill `z4-copia-drive` y en [Backups](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.uq0t7wzgq8o). Papelera: a) dejarla (Carlos, 1-ene).
    - Ficheros en `~/work/agent-hz498/20261231-llaves-copias/guion/`: `do-backup.antes.sh`, `do-backup.sh` (nuevo), `prueba-do-backup.sh` (nuevo 13/13; viejo falla 6). Nombre nuevo de la copia: `db.dump-FECHA.sql.gz.enc`; `z4-copia-comprueba.sh` ya lee los dos.
    - Al instalar en cada web: el protocolo de Backups (abajo).
    - **No bajar `backups-automaticos@` a Colaborador** hasta que las webs lleven el guion nuevo.
    - **PILOTO HECHO en pr-elcorreodelorinoco-hz442 (1-ene, 21:52):** guion nuevo instalado y con commit local. Copia real 21:51: 31 s, 5 MB de disco, sin `tmp.sql`, ningún `.gz` nuevo en la papelera; `z4-copia-comprueba.sh`: ENTERA, 66 tablas. Deshacer: `cat /root/z4-copias-20270101-guion/do-backup.sh > /z4/web/config/backups-gdrive/scripts/do-backup.sh`. Documentado: [historial de z4stack](https://docs.google.com/document/d/1zjYVqCUAz22FmiwzTeQGCyF6rxnRgGojYRnCgbSCmUs/edit#heading=h.mkf12f663u0p), nota en «Restaurar dump de base de datos», HZ442, Backups y ficha. **No proponer el push desde Orinoco:** 69cdf0c va encima de 6d67a33, que se queda en local (Carlos, 31-dic, chat de avisos Solid); el guion nuevo llegará a `master` desde z4studios-com-hz455. Copia automática del 2-ene, 04:40: en Drive, 30 MB, papelera limpia (sin descifrar).
  - (c) `backupsz4studios@` (12 webs, Corner Salud entre ellas): antes, copia de prueba a mano en swaspain.com.
  - (d) cerrar los ficheros de las llaves (firmas de root: Orinoco, staging, iap-hz512).
  - Al cerrar el Paso 2: documentarlo en Backups (añadido a la entrada del 31-dic si es el mismo día; si no, entrada nueva) y la línea en Documentación interna → Google Workspace.

## Ahora (2-ene, 21:0x)
- **Restauración probada en staging-hz499 (2-ene, 16:55-17:09):** 7,3 GB, 117 tablas idénticas, 14,5 min. Guion NO instalado allí (motivo en pendientes, 2-ene). No cubre: subir una base grande a Drive ni restaurar un fichero bajado de Drive. [Detalle](https://docs.google.com/document/d/1zjYVqCUAz22FmiwzTeQGCyF6rxnRgGojYRnCgbSCmUs/edit#heading=h.vplkh3wva1f).
- **z4studios-com-hz455, HECHO (2-ene, 20:56; «1. OK» a [9]):** InnoDB 136 tablas; copia real 36 s, ENTERA, sin disco ni `.gz` nuevo en la papelera. Commit local 50ce3b9 (`master`), push de Carlos. Deshacer: `/root/z4-copias-20270102-guion/`. `backups` añadido a `z4-logs`. Falta ver la automática del 3-ene, 00:30.
- **Protocolo creado («2. Ok»):** [Backups → Protocolo](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.ds547vshbx0a). Se llega desde el Índice General.
- **Duda de Carlos (2-ene): ¿tiene la clave y se abren las copias?** La clave del servidor abre las viejas y las nuevas (probado). Que esté en su Excel (de cliente y de Tecnología), sin comprobar: lo mira él con la orden del protocolo ([11]). No seguir con Dolibarr, IAP ni PR sin saberlo.
- Siguiente: Dolibarr, iap-hz512 y PR (con él delante). Smart TV se salta (pasa a estática).

## Aparcado
- Para el paso 4 (ficha de smarttvnoticias.com, 31-dic): Claude ya tiene lectura en z4-smarttvnoticias-com-hz473, pero esa web está en camino de salir de su servidor (propuesta: estática). No sirve como piloto de z4stack; elegir otra web no VIP con z4stack. De las cinco que suben cada 4 h, son VIP PR, IAP, Dolibarr y z4studios.com.
- Encontrado de paso (metadatos, sin abrir): tres `service-account.json` de GA4/GSC en 644 en resources-hz458; `.env` en 664 en pr-blogelcerebrodeaparicio-hz438 y pr-diazaparicio-hz441.
- La unidad se llena hacia mediados de marzo de 2027 (~11 de 12 TB, ~430 GB/mes).
