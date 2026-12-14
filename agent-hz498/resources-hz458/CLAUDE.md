# CLAUDE.md — resources-hz458 (PRODUCCIÓN)

> Claude trabaja desde agent-hz498. Las rutas son de resources-hz458. Leer: `ssh resources-hz458` (agent, sin sudo ni docker). Root: `ssh resources-hz458-root 'sudo -n …'` (agent-root, certificado corto `root-resources` que firma Carlos). Root por docker como akuario (`resources-hz458-admin`, imagen `akeeba-cron-2-cron-akeeba`, siempre `--pull=never`): solo como excepción puntual con OK de Carlos.

## Qué es
VM 105 de Proxmox en el host `hz447` (OVH). Hostname `z4-resources-hz458`, 188.165.132.133, Ubuntu 22.04, SSH 22400. **Producción**: servidor git y sftp de Z4 (migrado de hz401; `git.cookinapps.com`), matrículas (backend Node con MongoDB, nginx y certbot), bot de Telegram, cron de Akeeba. Datos generales: [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0).

## Documentos
- Ficha e historial: [Servidor resources](https://docs.google.com/document/d/1PMGr0nY_rJB-Y3w-tWJ6EKcvIpvBUi3L3-UUscSLrqg/edit?tab=t.0).
- Host: [HZ447 - Hypervisor 001](https://docs.google.com/document/d/1LAuahHyA539skkTnc79-yxchtBoXYuJf8kkdOixrJDM).

## Reglas
- Producción: nada que cambie sin OK de Carlos. Antes de cambiar permisos o dueños, mirar qué proceso lee el fichero y con qué uid (ver Hechos, 7-dic).
- Secretos (`.env`, `config.env`, `identity.pem`, llaves TLS): no mostrarlos nunca; solo recuentos o campos sueltos.
- Disco pequeño (29 GB): antes de subir o generar algo grande, mirar `df -h /` (1-dic-2026: un push lo llenó).

## Estado
Hechos y pendientes en `.claude/`. Lo hecho aquí desde foros-hz470 antes del 7-dic (disco del 1-dic, baja de Yago, certificados del 6-dic): `../foros-hz470/.claude/hechos.md` y el doc del servidor.
