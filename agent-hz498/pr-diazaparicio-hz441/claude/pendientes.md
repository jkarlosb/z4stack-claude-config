# Pendientes — pr-diazaparicio-hz441

Incidente del 10-dic-2026 cerrado (web en marcha desde las 22:04). Detalle en el historial del cliente (enlace en CLAUDE.md).

## Hecho el 11-dic-2026 (vía libre de Carlos: borrar y que el disco no se llene más)
- Disco del 98 % al 54 %: journal limitado (`/etc/systemd/journald.conf.d/z4.conf`, 200M) y journals de 2018-2020 de otras máquinas borrados; 20 copias infectadas borradas (lista en `/root/z4-copias-infectadas-borradas-20261211.txt`).
- `/etc/logrotate.d/z4web`: logs de nginx y de los contenedores (`*-json.log`) a 200M, 1 copia comprimida, copytruncate. El de `web` (1,7G) ya rotado.
- `/etc/cron.daily/z4-akeeba-logs`: comprime los logs de Akeeba de más de 7 días y borra los comprimidos de más de un año (en la primera pasada borró los de abr-2024 a dic-2025: no estaba previsto, avisado).
- Alerta de disco: `/usr/local/sbin/z4-alerta-disco.sh` (sha256 `e7ac253d…`, igual que staging) y `/etc/cron.d/z4-alerta-disco` (umbral 80 %). **Falta la credencial** `/etc/z4/alertas-smtp.conf` (copiarla desde staging, OK de Carlos el 11-dic) y la prueba con umbral 1.
- Binlogs: no hay (MySQL 5.6, `log_bin=0`).
- Joomla: contraseña aleatoria en los 4 usuarios con acceso al panel (342, 344, 345, 587) y sesiones cerradas. Copia de sus filas en `/root/z4-joomla-admins-antes-20261211.sql` (vuelta atrás: `mysql z4joomla <` esa copia). Decisión de Carlos: nadie las necesita; si hace falta, se entra por CLI o BD.

## Esperan a Carlos
1. **¿Rehacer el servidor?** Dato del 11-dic: el área de clientes no la usa nadie (último acceso de un cliente, 16-dic-2022; las cuentas de 2024 nunca entraron). Propuesta: web estática. Ver el chat del 11-dic / historial del cliente.
2. **Copias de Akeeba a Drive**: fallan desde el 2-jun con «Error 403: Insufficient permissions for the specified parent»: la cuenta de Google de Akeeba perdió el permiso de escritura en la carpeta. Arreglo: darle permiso de editor a esa cuenta (se ve en Akeeba Solo → perfil → post-procesado) o cambiar de carpeta o de cuenta.
3. Imágenes de Docker: `docker system df` dice 1,6 GB de imágenes recuperables; no se tocan (stack de 2020, puede no reconstruirse).

## Limpieza más adelante (Claude, con OK)
- Snapshot de DO del 13-nov (backup convertido; 1,56 $/mes): borrarlo hacia el 24-dic si la web sigue estable.
- `/z4/web/httpdocs.infectado-20261210` (1,8 GB, root 700) y `/z4/backup/z4joomla-infectada-20261210.sql.gz`: borrar a la vez.
- Incrementales de Akeeba del 23-nov al 9-dic (infectadas, ~35 MB): no entraron en el OK del 11-dic (era «jul a 22-nov»).
- Copias `.bck-20261210` de `docker-compose.yml` y `certbot/scripts/nginx-reload.sh`.
- El contenedor `sftp` (parado, `restart=no`, comentado en el compose): `docker rm sftp` cuando Carlos quiera.
