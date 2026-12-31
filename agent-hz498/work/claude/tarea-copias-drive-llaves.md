# Tarea: Copias en Drive - que ninguna web pueda leer ni borrar las de otras
- Chat: «Copias en Drive - Que ninguna web pueda leer ni borrar las de otras · 02db01a3», https://claude.ai/code/session_01RiKWLmGnTBnY6FRUSa5qRQ, id local `02db01a3-ad93-5f92-8ea9-307fcdd4a6c7` (`claude --resume 02db01a3-ad93-5f92-8ea9-307fcdd4a6c7`).
- Actualizado: 31-dic-2026, 02:28. Última lista: [2]. Última letra de bloque: F.
- Protocolo: no existe. Documento: [Backups](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.9u7dxcq0bjyk), «Diseño para más adelante: unidad de entrada». Skill: `z4-copia-drive` (solo subidas a mano).
- Pendientes: `pendientes-copias-de-las-webs-a-drive.md`; ligada a `pendientes-limpieza-y-rotacion-de-copias-en-drive-unidad.md`.

## Objetivo
Que ninguna web ni su servidor pueda leer ni borrar copias de otras, ni borrar las suyas ya subidas. Tipo: estructural; decide Carlos.

## Alcance y límites (Carlos, 31-dic-2026)
- «Solo lectura hasta que te dé el OK. No muestres ninguna llave ni pruebes a borrar nada en la unidad real.»
- En PR (hz492) no se entra. Piloto con una web no VIP. Ninguna web se queda sin copias durante el cambio.

## Aprobado por Carlos
Nada todavía.

## Hecho (solo lectura)
- Entregados los 5 puntos (daniel@, inventario, opciones, mejoras ya, fases) en la respuesta del 31-dic, 02:26 (bloques A-E). El inventario completo está ahí; guardarlo en pendientes y en Backups espera OK (pregunta 8). Salidas en bruto, en la carpeta temporal del chat.
- Lo principal: `backups-automaticos@` y `backupsz4studios@gmail.com` son Gestor de contenido en toda la unidad, igual que `mantenimientos@`. `backups-automaticos@` salía como Owner en Google Cloud el 19-dic. Llaves legibles por cualquier usuario en pr-elcorreodelorinoco-hz442 (tres juegos) y staging-hz499.
- `hechos.md` (17-dic) dice que a daniel@ no hay que quitarle permisos: contradice lo de hoy. Se corrige si Carlos confirma (pregunta 1).
- Recomendado: almacén con bloqueo de borrado, piloto en Backblaze B2 (~42 $/año con 0,5 TB; ~167 $/año con 2 TB). Buscado en el Cerebro de Zerebro: no había análisis ni decisión previa.
- Root para cerrar permisos: los ficheros son de root, akuario o macconian; `agent-web` solo ejecuta `z4-wp` y `z4-wp-copia` como www-data, y el Orinoco no lo tiene.

## Siguiente paso
Esperar la respuesta de Carlos a [2]. Si da OK a la 5: apuntar permisos actuales, mirar qué proceso lee cada fichero y con qué uid, cerrar y comprobar la copia siguiente. Si da OK a la 3: traerle región UE, contrato RGPD y caducidad por carpetas de B2 antes de contratar.

## Espera a Carlos ([2]; el número y la letra son los del chat)
1 (A) quitar daniel@ y backups@ y añadir un segundo Administrador. 2 (B) quitar Owner/Editor a las dos cuentas de servicio. 3 (C) almacén con bloqueo, piloto en B2. 4 (D) bajar los tres roles a Colaborador, en orden: mantenimientos@, backups-automaticos@ (tras la copia de las 08:30), backupsz4studios@. 5 (D) cerrar permisos en Orinoco, staging e iap-hz512 (tres firmas de root). 6 (D) ¿2FA de backupsz4studios@? 7 (E) swaspain.com como piloto. 8 (E) guardar el inventario. 9 (F) revisar en solo lectura otros ficheros con claves abiertos.

## Aparcado
- Encontrado de paso (metadatos, sin abrir): tres `service-account.json` de GA4/GSC en 644 en resources-hz458; `.env` en 664 en pr-blogelcerebrodeaparicio-hz438 y pr-diazaparicio-hz441.
- La unidad se llena hacia mediados de marzo de 2027 (~11 de 12 TB, ~430 GB/mes): la limpieza no puede esperar a la fase 4.
