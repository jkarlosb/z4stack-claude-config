# CLAUDE.md — staging-hz499 (STAGING de PR; script de evidencias de mantenimiento Z4)

> Claude trabaja desde agent-hz498 (desde el 6-dic-2026 ya no está instalado aquí). Este fichero vive en agent-hz498 (`~/work/staging-hz499/`); las rutas que nombra son de staging-hz499 y absolutas. Leer y buscar: `ssh staging-hz499` (agent). Editar `/z4/web`: sshfs en `~/mnt/staging-hz499` (como www-data). Contenido de WordPress: `staging-hz499-web` (agent-web). Root: `ssh staging-hz499-root 'sudo -n …'` (agent-root, certificado corto que firma Carlos). Root por docker (`wordpress:php8.3-fpm`), solo como excepción puntual con OK de Carlos. Detalle en `/home/agent/work/CLAUDE.md`.

## Qué es esto
Staging de prnoticias.com (nombre clave **`staging-hz499`**; lo identifica también `/z4/staging/docker-compose.staging.yml`). Aquí se sacó de `auto-maint.sh` el script `z4-evidencias.sh` (capturas, PageSpeed, comparación y subida a Drive para los mantenimientos de z4stack; v11) y `z4-drive.sh` (sube a Drive lo que se le indique). `testweb/` = `/z4/web/maintenance/testweb/`.

**Ojo:** el dominio no cambia. Desde este servidor y sus contenedores, `prnoticias.com` apunta a **PRODUCCIÓN**: las capturas y PageSpeed miden producción (aceptado).

## Documentos del cliente (prnoticias.com)
- Historial: [Historial web PR parte 2](https://docs.google.com/document/d/1uD6BcJF0Yk4E7A6LxIo-hlcr4ufPfq0VwZEr4zHMXuQ) (entradas por técnico; lo de Claude va bajo «Carlos»).
- Ficha técnica: [Ficha y antes de actualizar](https://docs.google.com/document/d/1a3Rqp44obFhFRw1PsjxYMiWDIlBhctUtidgDpwk1Sm4) (los hardcodeos van en Intervención → Harcodeos).
- Doc del servidor de staging: [staging](https://docs.google.com/document/d/1vUOxaM31luQRZmC9eXhtAg7JsOFPkOkkH9m5RfZCI6U).

## Archivos
| Ruta | Qué es | ¿Se puede tocar? |
|---|---|---|
| `/z4/web/maintenance/auto-maint.sh` | Script **original**, la referencia de cómo deben funcionar las cosas | **NO** |
| `/z4/web/maintenance/z4-evidencias.sh` | Script nuevo (v11) | Solo con aprobación |
| `/z4/web/maintenance/z4-drive.sh` | Sube archivos o carpetas a Drive, tal cual o en `.tar.gz` (`--help`) | Solo con aprobación |
| `testweb/screenshots.js`, `testweb/compare.js` | Capturador y comparador (modificados; originales en `*.bak`, si existen) | Solo con aprobación |
| `testweb/screenshots_urls.json`, `package.json`, `package-lock.json` | Lista de URLs y dependencias | **NO** |
| `testweb/screenshots/{antes,despues}/{capturas,velocidad}/`, `diff/` | Salida del script | Las borra el propio script |
| `/z4/web/maintenance/rclone/rclone.conf` | Credenciales de Drive (remoto `z4maint:`) | **NO. No mostrar nunca su contenido** |
| `/z4/web/config/.env` | Configuración de la web | **NO.** Para una variable: `grep '^Z4_DOMAIN=' …` |

## Reglas obligatorias
1. **Cambios mínimos.** No cambies ningún comportamiento sin aprobación explícita. Antes de editar: qué cambias y por qué, el diff, y espera el «sí». Los cambios se numeran: el último aprobado es el 20, más A–G (tabla y commits en `.claude/hechos.md`); 21-23 aprobados y sin hacer (pendientes).
2. **El original es la referencia.** Si algo funcionaba en `auto-maint.sh`, no se rompe. Ante la duda, compara con el original y dilo. No «mejores» nada que no se haya pedido; proponlo y espera.
3. **Honestidad.** Distingue lo comprobado de lo deducido. Verifica con comandos de solo lectura antes de proponer una solución.
4. **Orden de pruebas:** `bash -n` / `node --check` → comandos de solo lectura → ejecución real.
5. **Pide permiso antes de ejecutar:**
   - `z4-evidencias.sh --capturas`: crea un usuario en WordPress y en producción puede desactivar el 2FA.
   - `auto-maint.sh`.
   - Cualquier `wp` que escriba.
   - `docker-compose`, `rsync`, `apt`, reinicios.
   - `chown`/`chmod` fuera de `testweb/`.
   - `rm -rf` fuera de `testweb/screenshots/`.
6. **Secretos:** no imprimas `rclone.conf`, el `.env` completo ni la clave de PageSpeed.
7. **Guardar el estado:** sección P del global. Aquí solo reglas y un Estado corto; respaldo en `claude-config` (`agent-hz498/staging-hz499/`) con `sync.sh`.
8. **Contenedores parados salvo cuando se use la web** (Carlos, 27-dic-2026). Antes de usarla: `docker start db ocache web server`; al terminar, `docker stop -t 120` de `server`, `web`, `ocache` y, al final, `db`. Los dos, con root y firma de Carlos.

## Estado (14-dic-2026)
- **Pendientes:** `.claude/pendientes.md`. Léelo al empezar una tarea nueva o cuando Carlos diga «Lee el Estado».
- **Hechos comprobados** (script, Docker, Drive, correo, MySQL, prod `hz492`, tabla de cambios 1–20 y A–G): `.claude/hechos.md`. Léelo antes de proponer o ejecutar nada sobre esos temas.
