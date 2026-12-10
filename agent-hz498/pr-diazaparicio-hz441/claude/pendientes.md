# Pendientes — pr-diazaparicio-hz441

Incidente del 10-dic-2026 cerrado (web en marcha desde las 22:04). Detalle en el historial del cliente (enlace en CLAUDE.md).

## Esperan a Carlos
1. **Disco al 95 %** (1,3 GB libres): liberar el journal (2,3 GB; `journalctl --vacuum-size=200M`) y las copias locales infectadas (`/z4/web/maintenance/backups/site-*-202607*` a `-20261122*`, ~4,5 GB). Borrar es irreversible: con su OK.
2. **Contraseñas de los administradores de Joomla**: cambiarlas (la base es la del 2-jun; no se sabe si el atacante las tenía).
3. **¿Rehacer el servidor?** Ubuntu 18.04 y Joomla 3 sin soporte, mismas extensiones: puede volver a hackearse. La raíz es un droplet nuevo con Ubuntu y PHP actuales.
4. **Copias de Akeeba a Drive**: paradas desde mayo de 2026 (las locales sí se hacen).

## Limpieza más adelante (Claude, con OK)
- Snapshot de DO del 13-nov (backup convertido; 1,56 $/mes): borrarlo hacia el 24-dic si la web sigue estable.
- `/z4/web/httpdocs.infectado-20261210` (1,8 GB, root 700) y `/z4/backup/z4joomla-infectada-20261210.sql.gz`: borrar a la vez.
- Copias `.bck-20261210` de `docker-compose.yml` y `certbot/scripts/nginx-reload.sh`.
- El contenedor `sftp` (parado, `restart=no`, comentado en el compose): `docker rm sftp` cuando Carlos quiera.
