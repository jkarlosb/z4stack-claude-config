---
name: z4-copia-drive
description: Subir a Google Drive una copia de una web de Z4 (antes de un cambio, de una migración o de una baja), comprobar que una copia de Drive está entera o decidir en qué carpeta va - unidad «Backups webs», permisos, firma, script z4-copia-drive.sh y comprobación de md5. Úsala antes de subir una copia a Drive, antes de leer o comprobar una que ya está allí y antes de preguntar a Carlos dónde se guarda.
---

# Subir una copia a Drive
(Carlos, 21-dic-2026: le pedí la carpeta de Alavela, que ya existía y ya tenía el permiso. «Tú ya deberías saber dónde se guarda».)

**Documento de Z4:** [Backups](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit): «Estrategia que usamos en Z4», «MD5» y «Usar Google Drive» (qué cuentas suben). Su apartado «Subir backups a la nube de Google Drive» usa `gdrive`, que ya no usamos: aquí, `z4-drive.sh`.

1. **Carpeta, la busco yo.** Unidad [Backups webs](https://drive.google.com/drive/folders/0AMoxp1D20YyiUk9PVA), carpeta con el dominio; en Drive, `search_files` con un trozo del nombre, porque puede llevar erratas (la de Alavela es `alavelayatching.com`). Bajas: «Clientes dados de baja». **Si no existe,** se lo digo a Carlos con el enlace de la unidad y él la crea.
2. **Permiso, lo miro yo:** `get_file_permissions` de la carpeta; `mantenimientos@backups-automaticos-38732.iam.gserviceaccount.com` tiene que ser `writer` o `fileOrganizer`. Si falta, se lo pido a Carlos.
3. **Subcarpeta:** `AAAAMMDD-HHMM-<motivo>`, con la hora de la copia (`20261217-1909-antes-de-accesibilidad`). Si hay que guardarla para siempre, en `_hitos/` de esa web, y lo decide Carlos (regla de retención aprobada: pendientes → «Limpieza y rotación de copias en Drive»).
4. **Firma:** `z4-firma root-staging +30m ~/.ssh/z4-ca-mac/llaves/z4-staging-hz499.pub "subir a Drive la copia de <web>"`. Recordar a Carlos que abra la tapa del portátil. En una sesión `tg-*`, el certificado va en la carpeta de la tarea.
5. **Subir:** `~/claude-config/agent-hz498/scripts/z4-copia-drive.sh <id carpeta> <subcarpeta> <certificado> <ficheros…>`, con la copia y sus huellas (`SHA256SUMS`). No pisa nada, compara los md5 y borra lo de staging. Solo está hecha si termina en «IGUAL».
6. **Apuntarlo** en el historial del cliente, con el enlace a la subcarpeta. Lleva datos personales: no se comparte.

**No vale para una web hackeada o sospechosa:** su copia no entra en agent-hz498 ni en staging (global, sección H).

**Antes de dar la copia por buena:** los md5 iguales dicen que se subió entera, no que se pueda restaurar. Si no se ha probado a restaurarla, se dice.

**Comprobar una copia de z4stack:** siempre con `~/claude-config/agent-hz498/scripts/z4-copia-comprueba.sh <servidor>-root <carpeta>/<fichero>`, que vigila el disco y corta. Nunca a mano. Otro `docker run`, siempre con `--log-driver none`: Docker guarda en disco todo lo que sale por pantalla. (22 y 31-dic-2026: llenó iap-hz512 y pr-elcorreodelorinoco-hz442; la web cayó 17 minutos.)

## Pendiente
- Subir desde agent-hz498 sin pasar por staging-hz499 (Carlos, 27-dic-2026, para otro momento): pendientes de agent-hz498 → «Copias de las webs a Drive: que una web infectada no pueda tocarlas». Se quita al cerrarlo.
