# Ficha: elcorreodelorinoco.com (El Correo del Orinoco)
<!-- z4-ficha (lo leen los hooks)
nombres: elcorreodelorinoco.com, elcorreodelorinoco, correo del orinoco, orinoco
ssh: pr-elcorreodelorinoco-hz442
-->
Cómo está la web HOY. El historial, los hardcodeos y los pasos de mantenimiento viven en Drive y aquí solo se enlazan. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Sin contraseñas ni tokens.

**Revisada:** 31-dic-2026, 15:20, por dentro. Lo que lleva «documentos» no está comprobado.

## Qué es
- Web de noticias en WordPress, de E-Contenidos (Pedro Aparicio). No es VIP; prioridad 500; con mantenimiento; si cae, no es urgencia (Z4 Servers).
- WordPress 6.7.12 (30-dic, visto desde fuera saltando la caché). Tema Typo con la licencia caducada.
- **No mover esta web de IONOS:** «en todo caso preguntar a Carlos por temas legales. DO no es una opción» (Z4 Servers → Webs).
- **No publica desde el 15-jul-2019** (última noticia del feed, visto el 31-dic-2026). Lo único nuevo en `uploads` este año es la caché del tema. Carlos, 31-dic-2026: «esa web no es importante».

## Documentos
- [HZ442](https://docs.google.com/document/d/1lXn39W7T_LcFVA5L92khOAHR-tXANR3oDIxkwaVSZbE/edit): servidor.
- [EC parte 1](https://docs.google.com/document/d/1xqxar3G_7XuGCvobxpn5U7JBUu7KJaZaT4PVoxu3uDk/edit) → «Proyecto El Correo Del Orinoco»: historial y «Antes de actualizar».

## Servidor y acceso
- IONOS VPS M (2 vCore, 2 GB, 80 GB), 82.223.1.156, puerto 22400, Ubuntu 20.04.5 (674 días sin reiniciar y con reinicio pendiente), z4stack antiguo (contenedores `server web db certs`), Cloudflare delante.
- **Acceso de Claude desde el 31-dic-2026:** lectura con `agent` (certificado hasta el 30-ene-2027, probado); root con certificado corto `root-orinoco` (probado). `nginx_access.log` ya se lee; para lo demás haría falta `z4-alta-logs.sh server web db certs` y el paquete `acl`: no se instala (Carlos, 31-dic).
- **Copias: cómo y cada cuánto, en [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups»** (un solo sitio; aquí, solo lo que hace falta para tocarlas). Aplicado el 31-dic-2026, 15:10; volcado de prueba comprobado en Drive con `z4-copia-comprueba.sh` (66 tablas; sin probar a restaurar).
  - **Desde el 1-ene-2027, guion nuevo (primera web que lo tiene):** la base de datos va en tubería directa a Drive, ya cifrada, y se llama `db.dump-FECHA.sql.gz.enc`. Cómo se restaura y cómo se deshace: [historial de z4stack](https://docs.google.com/document/d/1zjYVqCUAz22FmiwzTeQGCyF6rxnRgGojYRnCgbSCmUs/edit#heading=h.mkf12f663u0p). Commit local 69cdf0c, sin subir (push de Carlos).
  - El horario sale de `Z4_BCK_*_CRON` de `/z4/web/config/.env` y solo cambia al **recrear** el contenedor: en `/z4/web/config`, `docker compose --profile backups up -d --no-deps backups` (con `--no-build` esta versión de compose da error; usa la imagen que ya hay). Antes del 31-dic: `/root/z4-copias-20261231-env/env.antes`. Antes del 2-ene-2027 (base de datos cada mes): `/root/z4-copias-20270102-165356-env/env.antes`.
  - `docker compose up` a secas no arranca `backups` (tiene perfil): tras una restauración, `docker start backups`.
  - La línea `--data` sigue en el cron, pero con `Z4_BCK_DATA_BACKUP=false` no hace nada ni para la base de datos.
  - Carlos, 31-dic: «si la web falla se pone el backup de 2020 o el que haya». Candidata a estática. ManageWP: su plugin no está en la web.

## Ojo
- **El disco se llenaba:** 100 % el 18-feb-2025 (dejó vacío `wp-config.php`) y el 22-dic-2025, y el 31-dic-2026 de la 01:41 a las 01:58 por una orden mía (la web cayó). **31-dic-2026, 15:20: 48 %, 39 GB libres**, tras borrar los restos de la restauración de 2025 (`/z4/web.20251223` y, de `/home/macconian`, `httpdocs`, `data` y `web`; sus registros y configuración, en `/root/z4-restos-web.20251223/`) y rotar `nginx_access.log`.
- Rotación de registros desde el 31-dic-2026: `/etc/logrotate.d/z4-web-logs` (logrotate del servidor, porque este z4stack no tiene contenedor `cron`): al llegar a 1 GB, 5 copias comprimidas.
- El «safe update» de ManageWP del 22-dic-2025 rompió los enlaces de las noticias y se restauró entero. Los plugins de AIT no se actualizan.
- `yago`, `macconian` (Maka) y `blumer` bloqueados el 31-dic-2026 (deshacer: `/root/z4-baja-*`). `blumer` era Berta, antigua colaboradora. `/home/macconian` guarda además la llave `id_rsa_sftp_hz458` (sin abrir; ya conocida en `pendientes-incidente-llaves-ssh-holaducha.md`).
- Z4 Servers → «Webs» da como último mantenimiento el 3-sep-2024; en EC parte 1 hay uno de Maka del 22-dic-2025.

- El guion de copias (`do-backup.sh`) ya no escribe contraseñas en su registro (31-dic-2026, commit local 6d67a33, sin subir: el push es de Carlos). Los registros antiguos sí las llevan: `/z4/web/logs/backups/` sigue en 750 y no se da lectura a `agent`.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
