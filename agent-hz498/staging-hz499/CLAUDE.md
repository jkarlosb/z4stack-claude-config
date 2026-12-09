# CLAUDE.md — Script de evidencias de mantenimiento Z4 (servidor de STAGING)

> **Desde el 6-dic-2026 Claude trabaja desde agent-hz498**, no en este servidor. Las rutas son de staging-hz499: leer y buscar con `ssh staging-hz499` (usuario agent); editar `/z4/web` por sshfs en `~/mnt/staging-hz499` (como www-data). Root: `staging-hz499-root` (`agent-root` con certificado corto que firma Carlos; `ssh staging-hz499-root 'sudo -n …'`). Root por docker (`wordpress:php8.3-fpm`), solo como excepción puntual con OK de Carlos. Detalle en `/home/agent/work/CLAUDE.md`. La memoria de antes está en `.claude/memoria-*.md`.

## Qué es esto
Este archivo vive en `/z4/CLAUDE.md`, fuera de `/z4/web`, para que no lo borre la sincronización de prod a staging. Todas las rutas son absolutas. `testweb/` significa `/z4/web/maintenance/testweb/`.

Estamos sacando de `auto-maint.sh` un script independiente, `z4-evidencias.sh`, que hace **capturas de pantalla, PageSpeed, comparación de capturas y subida a Google Drive** para los mantenimientos web en z4stack. Se trabaja en el servidor de **staging**, cuyo nombre clave en Z4 Studios es **`staging-hz499`** (lo identifica también el archivo `/z4/staging/docker-compose.staging.yml`).

Además existe `z4-drive.sh`, que solo sube a Drive lo que se le indique, reutilizando la subida de `z4-evidencias.sh` (19-nov-2026).

**Ojo:** el dominio no cambia. Desde este servidor, y desde sus contenedores, `prnoticias.com` apunta a **PRODUCCIÓN**. Las capturas y PageSpeed miden producción, y eso es aceptado.

## Documentos del cliente (prnoticias.com)
- Historial: «Historial web PR parte 2», https://docs.google.com/document/d/1uD6BcJF0Yk4E7A6LxIo-hlcr4ufPfq0VwZEr4zHMXuQ (entradas por técnico; lo de Claude va bajo «Carlos»).
- Ficha técnica: «Ficha y antes de actualizar», https://docs.google.com/document/d/1a3Rqp44obFhFRw1PsjxYMiWDIlBhctUtidgDpwk1Sm4 (los hardcodeos van en Intervención → Harcodeos).

## Archivos
| Ruta | Qué es | ¿Se puede tocar? |
|---|---|---|
| `/z4/web/maintenance/auto-maint.sh` | Script **original**, la referencia de cómo deben funcionar las cosas | **NO** |
| `/z4/web/maintenance/z4-evidencias.sh` | Script nuevo (v10) | Solo con aprobación |
| `/z4/web/maintenance/z4-drive.sh` | Sube archivos o carpetas a Drive, tal cual o en `.tar.gz` (`--help`) | Solo con aprobación |
| `/z4/web/maintenance/testweb/screenshots.js` | Capturador Puppeteer (ya modificado; el original está en `screenshots.js.bak`, si existe) | Solo con aprobación |
| `/z4/web/maintenance/testweb/compare.js` | Comparador (modificado; el original está en `compare.js.bak`) | Solo con aprobación |
| `/z4/web/maintenance/testweb/screenshots_urls.json`, `package.json`, `package-lock.json` | Lista de URLs y dependencias | **NO** |
| `/z4/web/maintenance/testweb/screenshots/{antes,despues}/{capturas,velocidad}/`, `diff/` | Salida del script | Las borra el propio script |
| `/z4/web/maintenance/rclone/rclone.conf` | Credenciales de Drive (remoto `z4maint:`) | **NO. No mostrar nunca su contenido** |
| `/z4/web/config/.env` | Configuración de la web | **NO.** Para leer una variable: `grep '^Z4_DOMAIN=' …` |

## Reglas obligatorias
1. **Cambios mínimos.** No cambies ningún comportamiento sin aprobación explícita del usuario. Antes de editar: explica qué cambias y por qué, enseña el diff y espera el "sí". Numera los cambios; el último aprobado es el 20, más los cambios A–G. Commits en `/z4/web` (rama `prnoticias.com`): `6ad86a5`, `7b96164`, `1ed0634`, `90a4cd4` (prompt), `ebad449` (19), `9f24bf6` (20).
   - `z4-drive.sh` (sin numerar): `74f268e`, `f8a1ee8`, `f40fe9b`, `456a937`, `55e95d9`, `0796ca2`, `8494762` (registro de las 19 pruebas).
   - Este CLAUDE.md y `.claude/` (hechos, pendientes y la memoria de antes en `memoria-*.md`) se respaldan en `claude-config` (`agent-hz498/staging-hz499/`) con `sync.sh` desde agent-hz498.
2. **El original es la referencia.** Si algo funcionaba en `auto-maint.sh`, no se rompe. Ante la duda, compara con el original y dilo. No "mejores" nada que no se haya pedido; proponlo y espera.
3. **Honestidad.** Distingue lo comprobado de lo deducido. Verifica en el servidor con comandos de solo lectura antes de proponer una solución. Si una hipótesis falla, dilo claramente.
4. **Orden de pruebas, de menos a más riesgo:** `bash -n` / `node --check` → comandos de solo lectura → ejecución real.
5. **Pide permiso antes de ejecutar:**
   - `z4-evidencias.sh --capturas`: crea un usuario en WordPress y en producción puede desactivar el 2FA.
   - `auto-maint.sh`.
   - Cualquier `wp` que escriba.
   - `docker-compose`, `rsync`, `apt`, reinicios.
   - `chown`/`chmod` fuera de `testweb/`.
   - `rm -rf` fuera de `testweb/screenshots/`.
6. **Secretos:** no imprimas `rclone.conf`, el `.env` completo ni la clave de PageSpeed.
7. Versiones fijas: regla general, sección H del global.
8. Respuestas en español, directas, con los comandos listos para copiar.
9. **Guardar el estado:** sección P del CLAUDE.md global. Aquí solo van las reglas y un Estado corto; los hechos y los pendientes, en `.claude/hechos.md` y `.claude/pendientes.md`.

## Estado (6-dic-2026)
- **Hechos comprobados** (script, Docker, Drive, correo, MySQL, prod `hz492`): `.claude/hechos.md` (en agent-hz498). Léelo antes de proponer o ejecutar nada sobre esos temas.
- **Pendientes:** `.claude/pendientes.md` (en agent-hz498). Léelo al empezar una tarea nueva o cuando Carlos diga «Lee el Estado».
- Historial del 17 al 26-nov y tabla de cambios 1–20 y A–G: `.claude/memoria-historial-estado-z4.md` (solo si la tarea toca esos temas).
- Desde el 6-dic-2026 Claude trabaja desde agent-hz498 (alta terminada; ver `~/work/.claude/pendientes.md`).
