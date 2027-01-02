---
name: z4-copia-drive
description: Subir a Google Drive una copia de una web de Z4 (antes de un cambio, de una migración o de una baja), comprobar que una copia de Drive está entera o decidir en qué carpeta va - unidad «Backups webs», permisos, firma, script z4-copia-drive.sh y comprobación de md5. Úsala antes de subir una copia a Drive, antes de proponer o cambiar cada cuánto copia una web o cuántas copias se guardan, antes de leer o comprobar una que ya está allí, antes de borrar copias o de decir cuáles sobran y antes de preguntar a Carlos dónde se guarda.
---

# Subir una copia a Drive
(Carlos, 21-dic-2026: le pedí la carpeta de Alavela, que ya existía y ya tenía el permiso. «Tú ya deberías saber dónde se guarda».)

**Documento de Z4:** [Backups](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit): «Estrategia que usamos en Z4», «MD5» y «Usar Google Drive» (qué cuentas suben). Su apartado «Subir backups a la nube de Google Drive» usa `gdrive`, que ya no usamos: aquí, `z4-drive.sh`.

**Las copias grandes y las automáticas que se repiten no ocupan disco del servidor, solo de Drive** (Carlos, 1-ene-2027: «Así si una web ocupa el 90% del disco, se puede hacer un backup sin petar el disco»). Lo demás (una copia pequeña y puntual antes de un cambio), con sentido común: «no soy tan tajante, hablo en general». Una de esas copias se genera en tubería directa a Drive: ni el volcado, ni un temporal, ni el fichero final pasan por el disco, tampoco un momento, y a Drive solo llega cifrada o con sus permisos, nunca un intermedio sin cifrar. Vale para el guion de z4stack (`do-backup.sh`) y nuestros scripts. Un guion de copias recurrente no está probado hasta que funciona desde una carpeta donde no puede escribir. Si una herramienta solo sabe generarla en el servidor (Akeeba, UpdraftPlus), se lo digo a Carlos antes. (31-dic-2026: propuse dejar el volcado en el disco del servidor; el guion ya escribía ahí un `tmp.sql` sin comprimir y no lo vi.)

0. **¿Qué tiene contratado ese cliente? No lo doy por sabido.** Antes de copiar, o de proponer o cambiar cada cuánto copia una web:
   - Z4 Servers → Webs, columna «Mant. Web», dice si paga mantenimiento, no cuál. Solo hosting: las copias del hosting, no en Drive.
   - Qué incluye su mantenimiento: su documento «Servicios contratados». Si no lo deja claro, **pregunto a Carlos, Nuria o Aida y espero la respuesta**. Las tarifas de hoy («Servicios paquetizados», la web de Z4) no son las de los clientes de hace años.
   - En la propuesta, una línea «Contratado: <qué> (<quién lo ha dicho o dónde consta>)».
   - Toda copia programada lleva su rotación y un tope en GB, apuntados en la columna «Backups» de la hoja.
   - No afecta a la copia suelta de una baja, una migración o antes de un cambio nuestro.
   (Carlos, 1-ene-2027: «Cada cliente tiene un mantenimiento que tú no sabes, y DEBES preguntarnos a mí o al equipo y asegurarte, para saberlo». Le propuse copias sin mirar lo contratado y después di por buenas las tarifas de la web.)
1. **Carpeta, la busco yo.** Unidad [Backups webs](https://drive.google.com/drive/folders/0AMoxp1D20YyiUk9PVA), carpeta con el dominio; en Drive, `search_files` con un trozo del nombre, porque puede llevar erratas (la de Alavela es `alavelayatching.com`). Bajas: «Clientes dados de baja». **Si no existe,** se lo digo a Carlos con el enlace de la unidad y él la crea.
2. **Permiso, lo miro yo:** `get_file_permissions` de la carpeta; `mantenimientos@backups-automaticos-38732.iam.gserviceaccount.com` tiene que ser `writer` o `fileOrganizer`. Si falta, se lo pido a Carlos.
3. **Subcarpeta:** `AAAAMMDD-HHMM-<motivo>`, con la hora de la copia (`20261217-1909-antes-de-accesibilidad`). Si hay que guardarla para siempre, en `_hitos/` de esa web, y lo decide Carlos (regla de retención aprobada: pendientes → «Limpieza y rotación de copias en Drive»).
4. **Firma:** `z4-firma root-staging +30m ~/.ssh/z4-ca-mac/llaves/z4-staging-hz499.pub "subir a Drive la copia de <web>"`. Recordar a Carlos que abra la tapa del portátil. En una sesión `tg-*`, el certificado va en la carpeta de la tarea.
5. **Subir:** `~/claude-config/agent-hz498/scripts/z4-copia-drive.sh <id carpeta> <subcarpeta> <certificado> <ficheros…>`, con la copia y sus huellas (`SHA256SUMS`). No pisa nada, compara los md5 y borra lo de staging. Solo está hecha si termina en «IGUAL».
   Un servidor entero, o algo con llaves o contraseñas: `z4-copia-cifrada.sh` (cifra y sube en tubería; uso en su cabecera).
   ¿Qué copias hay ya de una web o un servidor?: `~/claude-config/scripts/z4-copias-de.sh <nombre>`, que mira también los nombres antiguos.
6. **Apuntarlo** en el historial del cliente, con el enlace a la subcarpeta. Lleva datos personales: no se comparte.

**No vale para una web hackeada o sospechosa:** su copia no entra en agent-hz498 ni en staging (global, sección H).

**Antes de borrar una copia, montar una rotación o decir cuáles sobran: [Copias que nunca se borran](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.a3kf9sqt66hl)**, entero. Lo mínimo:
- **Nunca se borran:** la original (la primera de cuando cogimos la web, la más importante), las hechas a mano después de crear la web, de un restyling grande o de una funcionalidad importante, la de antes de una migración y al menos una de cuando la web iba bien.
- **Antes de borrar cualquiera se pregunta a Carlos**, porque no tiene vuelta atrás: qué se borra, qué se queda y en qué carpeta, con las 10 primeras y las hechas a mano a la vista. Si una parece hecha a mano, cuenta como tal.
- Las de cada web, en Z4 Servers → Webs, «Backups», línea «NO BORRAR NUNCA».
(Carlos, 2-ene-2027: «Es la original… ya te dije que nunca deben borrarse». Le propuse dejar fuera la del Orinoco de 2020, que ya era intocable en la hoja.)

**Antes de dar la copia por buena:** los md5 iguales dicen que se subió entera, no que se pueda restaurar. Si no se ha probado a restaurarla, se dice.

**Comprobar una copia de z4stack:** siempre con `~/claude-config/agent-hz498/scripts/z4-copia-comprueba.sh <servidor>-root <carpeta>/<fichero>`, que vigila el disco y corta. Nunca a mano. Otro `docker run`, siempre con `--log-driver none`: Docker guarda en disco todo lo que sale por pantalla. (22 y 31-dic-2026: llenó iap-hz512 y pr-elcorreodelorinoco-hz442; la web cayó 17 minutos.)

## Pendiente
- `z4-copia-drive.sh` (paso 5) deja la copia un momento en el disco de staging-hz499: pasarlo a tubería, como `z4-copia-tuberia.sh`. Pendientes: `pendientes-copias-de-las-webs-a-drive.md`, 1-ene-2027.
- Subir desde agent-hz498 sin pasar por staging-hz499 (Carlos, 27-dic-2026, para otro momento): pendientes de agent-hz498 → «Copias de las webs a Drive: que una web infectada no pueda tocarlas». Se quita al cerrarlo.
