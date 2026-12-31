# Ficha: elcorreodelorinoco.com (El Correo del Orinoco)
<!-- z4-ficha (lo leen los hooks)
nombres: elcorreodelorinoco.com, elcorreodelorinoco, correo del orinoco, orinoco
ssh: pr-elcorreodelorinoco-hz442
-->
Cómo está la web HOY. El historial, los hardcodeos y los pasos de mantenimiento viven en Drive y aquí solo se enlazan. Sin contraseñas ni tokens.

**Revisada:** 31-dic-2026, 02:11, por dentro. Lo que lleva «documentos» no está comprobado.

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
- **Acceso de Claude desde el 31-dic-2026:** lectura con `agent` (certificado hasta el 30-ene-2027, probado); root con certificado corto `root-orinoco` (probado). `nginx_access.log` ya se lee; para lo demás falta `z4-alta-logs.sh server web db certs`, que necesita el paquete `acl`.
- **Copias en marcha desde el 31-dic-2026, 01:25** (contenedor `backups`, parado un año): base de datos cada día a las 04:40, ficheros y configuración el día 2. Copia del 31-dic comprobada en Drive (descifrada, 66 tablas y 107.076 ficheros; sin probar a restaurar). Los días 2 y 17 a las 05:00 para la base de datos y la web se corta. `docker compose up` no arranca ese contenedor (tiene perfil): tras una restauración, `docker start backups`. El horario sale de las variables `Z4_BCK_*_CRON` de `config/.env`. **Decidido por Carlos el 31-dic (sin aplicar, falta firma de root):** muy pocas copias: base de datos el día 2 de cada mes, ficheros y configuración el 2 de junio y de diciembre, y sin la copia `--data`; «si la web falla se pone el backup de 2020 o el que haya». Candidata a estática. ManageWP: su plugin no está en la web.

## Ojo
- **El disco se llena:** 100 % el 18-feb-2025 (dejó vacío `wp-config.php`) y el 22-dic-2025; mirarlo antes de escribir nada. **31-dic-2026: 87 %, 9,7 GB libres** (y lleno de la 01:41 a las 01:58 por una orden mía: la web cayó). Ocupan: `/z4/web.20251223` 17 GB, `/home/macconian` unos 8 GB, `/z4/web/httpdocs` 12 GB, `nginx_access.log` 4,4 GB sin rotar.
- El «safe update» de ManageWP del 22-dic-2025 rompió los enlaces de las noticias y se restauró entero. Los plugins de AIT no se actualizan.
- `yago`, `macconian` (Maka) y `blumer` bloqueados el 31-dic-2026 (deshacer: `/root/z4-baja-*`). `blumer` era Berta, antigua colaboradora. `/home/macconian` guarda además la llave `id_rsa_sftp_hz458` (sin abrir; ya conocida en `pendientes-incidente-llaves-ssh-holaducha.md`).
- Z4 Servers → «Webs» da como último mantenimiento el 3-sep-2024; en EC parte 1 hay uno de Maka del 22-dic-2025.

- El guion de copias (`do-backup.sh`) escribe contraseñas en `/z4/web/logs/backups/backups.log`: carpeta en 750, no dar lectura a `agent`; pendiente de corregir como en z4stack.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
