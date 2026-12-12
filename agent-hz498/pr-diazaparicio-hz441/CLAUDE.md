# CLAUDE.md — pr-diazaparicio-hz441 (producción, prioridad muy baja)

> Claude trabaja desde agent-hz498. Las rutas son de hz441. Root: `ssh pr-diazaparicio-hz441-root 'sudo -n …'` (agent-root, principal `root-diazaparicio`). Lectura: `pr-diazaparicio-hz441` (agent, principal `agent-diazaparicio`, aún sin certificado). **Solo vale la CA de fichero** (OpenSSH 7.6): `Z4_CA=~/.ssh/z4-ca-usuarios z4-firma root-diazaparicio +2h ~/.ssh/z4-ca-mac/llaves/z4-pr-diazaparicio-hz441.pub "<tarea>"`. Carlos entra con su alias `pr-diazaparicio-hz441` (akuario, sudo).

## Qué es
Droplet de DigitalOcean, 178.128.207.70, Ubuntu 18.04 (sin soporte), SSH 22400. **diazaparicio.com**, Joomla 3.10.12 (PHP 7.2.30) con el z4stack antiguo (`/z4/web/config/docker-compose.yml`: `server`, `web`, `db` mysql 5.6, `certs`, `nginx-gen`, `ocache`, `backups`). Prioridad muy baja (Carlos, 10-dic-2026); la web no cambia desde 2022.

## Documentos
- Historial: [Documentación interna - Diaz Aparicio](https://docs.google.com/document/d/1msoybwTr41Dq2By6eLlzzbV945Ds_llzB5O2em35Zb4/edit); entrada del incidente del 10-dic: [aquí](https://docs.google.com/document/d/1msoybwTr41Dq2By6eLlzzbV945Ds_llzB5O2em35Zb4/edit?tab=t.0#heading=h.eqlqnv6romwf); disco y admins, 11-dic: [aquí](https://docs.google.com/document/d/1msoybwTr41Dq2By6eLlzzbV945Ds_llzB5O2em35Zb4/edit?tab=t.0#heading=h.ng48xd4mqa6b); caída del 11-dic sin acceso de lectura: [aquí](https://docs.google.com/document/d/1msoybwTr41Dq2By6eLlzzbV945Ds_llzB5O2em35Zb4/edit?tab=t.0#heading=h.rta6u3nwktlu).

## Reglas
- **Hackeado (jun-dic 2026) y restaurado el 10-dic desde la copia de Akeeba del 2-jun-2026** (la última limpia; desde la del 2-jul, infectadas). Si vuelve a pasar: comparar con esa copia por CRC (`/z4/web/maintenance/backups/`).
- **Disco de 25G (11-dic-2026):** lo llenaban el journal, el log json de `web` y los logs de Akeeba. Topes: `journald.conf.d/z4.conf` (200M), `/etc/logrotate.d/z4web` (nginx y `*-json.log`, 200M), `/etc/cron.daily/z4-akeeba-logs` y alerta a tech@ al 80 % (`/etc/cron.d/z4-alerta-disco`). Sin binlogs (MySQL 5.6, `log_bin=0`). Copias limpias: la del 2-jun y desde la del 10-dic 23:30.
- Cambiar la carpeta `httpdocs` (mover o renombrar) obliga a reiniciar `web`, `server` y `backups`, que la montan; nginx resuelve `web:443` al arrancar.
- Revisión de Yago (regla O, 10-dic-2026): existían `yago` (uid 1002) y `macconian` (1001), con sudo y docker; sin la huella de Yago en ningún `authorized_keys`. Los dos bloqueados con `z4-bloquea-usuario.sh` (copias en `/root/z4-baja-*-20261210-*`).

## Estado
Pendientes en `.claude/pendientes.md`.
