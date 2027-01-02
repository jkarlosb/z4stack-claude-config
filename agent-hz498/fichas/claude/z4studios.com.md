# Ficha: z4studios.com
<!-- z4-ficha (lo leen los hooks)
nombres: z4studios.com, z4studios, z4 studios web, la web de z4
ssh: z4studios-com-hz455
-->
Cómo está la web HOY. El historial, los hardcodeos y los pasos de mantenimiento viven en Drive y aquí solo se enlazan. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 25-dic-2026, 05:35 (en el servidor y desde fuera).

## Qué es
- Web de Z4 Studios. Prioridad 1000 en Z4 Servers y VIP propia, justo por debajo de las VIP de clientes. La lleva Carlos.
- WordPress 7.1.5 con Elementor Pro; tema `z4studios-theme`, hijo de `hello-elementor` (24-dic). Tiene área privada de clientes (Ultimate Member).
- Cloudflare delante (24-dic).

## Documentos
- Historial y «¡Antes de actualizar o gestionar!»: [WEB - Z4 STUDIOS](https://docs.google.com/document/d/1_qWvjwbbAtdW3PzLUEmNSz7Z9YyG-mxzaHgrqzzg5Wo/edit#heading=h.1p3yukxgmxw)
- Servidor: [Sysadmin - Z4 STUDIOS](https://docs.google.com/document/d/1Vqnx6rYYz3pYUHXPTNcvDStk4iK35OlV-d-QlMhRgbg/edit) · [SEO - Z4 STUDIOS](https://docs.google.com/document/d/1DFmt9r76ukNJ1jCvoKtMxl_ANtZjVLtmwZVFjEPt1Lg/edit)
- Mis notas: `~/work/z4studios-com-hz455/CLAUDE.md` y `.claude/hechos.md` (landings, Elementor, hackeo).

## Servidor y acceso
- `z4studios-com-hz455`: droplet de DigitalOcean, 207.154.227.223, SSH 22400, Ubuntu 22.04, 2 CPU, 3,8 GB de RAM (24-dic).
- Disco: 40 de 78 GB, 52 % (24-dic, 17:39). Aviso por correo a tech@ por encima del 80 %, cada 15 min (`/etc/cron.d/z4-alertas`, 24-dic).
- auditd escribe solo en `/var/log/audit`; el journal ya no guarda copia (24-dic).
- Alias: `z4studios-com-hz455` (lectura), `-web` (contenido de WordPress), `-root` (firma corta).
- **Lectura de registros para `agent`: instalada el 31-dic-2026** (`/z4/web/logs` y `sudo -n z4-logs server|web|db|certs|cron|backups`; probada; `backups`, desde el 2-ene-2027). No hace falta root para leer registros.
- z4stack en `/z4/web`: `web`, `db`, `server`, `certs`, `cron` y `backups`. **Otra rama que la de PR**: no copiar cambios sin comparar.
- PHP: 4 procesos (antes 2; 24-dic, 02:54).

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».
- Base de datos, desde el 2-ene-2027 con el guion nuevo: va cifrada en tubería directa a Drive y se llama `db.dump-FECHA.sql.gz.enc` (una copia real comprobada: 136 tablas, todas InnoDB). Deshacer: `/root/z4-copias-20270102-guion/`. Cómo se hace: [protocolo en Backups](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.ds547vshbx0a). **Sin comprobar:** que las dos claves de cifrado estén también fuera del servidor (Excel; lo mira Carlos).
- Hay una de ficheros del 24-dic a las 04:41, descifrada entera desde Drive (52.465 ficheros). Restaurarla en una web no se ha probado.
- Solid Security ya no copia la base de datos (desactivado el 25-dic); las 18 copias que había, en Drive y borradas de la web (24-dic).
- Solid Security avisa de los plugins con fallos a carlos@, nuria@ y tech@ (30-dic). tech@ es el administrador nuevo `z4studios_tech` (21), creado ese día para recibirlos.

## Cachés
- WP Rocket con Rocket-Nginx y Cloudflare. Purgar los dos. El plugin de Cloudflare 4.14.5 purga todo con `(new \CF\WordPress\Hooks())->purgeCacheEverything()` (10-dic).

## Staging
- No consta ninguno (sin confirmar).

## Formularios, correo y medición
- Contacto (`/contacto/`): formulario de Elementor con reCAPTCHA (visto desde fuera, 24-dic). Correo con WP Mail SMTP. **Sin comprobar:** a quién llega y si el envío real funciona hoy.
- Etiqueta GTM-NF29QK7T (24-dic).

## Monitor
- Site24x7, «Z4 STUDIOS», www.z4studios.com. Caída: `/usr/local/bin/z4-caida-comprobar`.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
- Pruebas del hackeo del 2-dic-2026 (foros-hz470, Drive y snapshot «HACKEADA-…»): ni se tocan ni se borran.
- Permisos y roles, solo con Ultimate Member; el rol de clientes es `um_cliente`. UM está desactivado en ciertas URL por SEO.
- Los bloques compartidos de Elementor no se editan desde una landing. Al clonar por script, no copiar `_elementor_css`.
- El git del tema no es la fuente de la verdad, y su remoto lleva un token: no mostrarlo.
- nginx no lee `.htaccess`: lo que se proteja, en nginx.
- `/z4/web`: no hacer commits como root.
- `wp db export` necesita `--skip-ssl-verify-server-cert`.

## Últimos cambios
- 2-ene-2027, 20:56: guion nuevo de copias de la base de datos (commit local 50ce3b9, push de Carlos) y registros de `backups` legibles sin root; la web no se toca → [Sysadmin](https://docs.google.com/document/d/1Vqnx6rYYz3pYUHXPTNcvDStk4iK35OlV-d-QlMhRgbg/edit#heading=h.6qc3bssq05pq)
- 30-dic, 20:36: cuenta «Maka» (usuario 13, daniel@) sin rol y sin sesiones; no se borra → [historial](https://docs.google.com/document/d/1_qWvjwbbAtdW3PzLUEmNSz7Z9YyG-mxzaHgrqzzg5Wo/edit#heading=h.jhf43wd0e8jh)
- 29-dic, 13:22: quitada de root la llave antigua de Maka (root no entra por SSH) y borrados dos temporales de Claude; la web no se toca → [Sysadmin](https://docs.google.com/document/d/1Vqnx6rYYz3pYUHXPTNcvDStk4iK35OlV-d-QlMhRgbg/edit?tab=t.0#heading=h.3hjt7w2qhq9r)
- 31-dic, 02:30: lectura de registros para `agent`; la web no se toca → Sysadmin, entrada del 31 dic. `backups` no está en `z4-logs`: puesto y quitado a las 02:29; medido a las 02:43 que no hay motivo para excluirlo (su registro de Docker está vacío); Carlos, 31-dic, 15:1x: `backups` se lee en todas las webs de z4stack. Puesto aquí el 2-ene-2027.
- 28-dic, 16:43-16:52: muy lenta por un escáner (195.178.110.155, 1.971 peticiones de 16:43 a 16:48, ninguna con éxito) y solo 4 procesos de PHP. Confirmado en los registros el 31-dic; no fue cosa nuestra. Freno por decidir → Sysadmin, entrada del 31 dic.
- 25-dic: desactivada la copia de la base de datos de Solid Security → [historial](https://docs.google.com/document/d/1_qWvjwbbAtdW3PzLUEmNSz7Z9YyG-mxzaHgrqzzg5Wo/edit#heading=h.jhf43wd0e8jh)
- 24-dic, 17:28-17:45: disco al 52 %, copia de ficheros semanal y alerta de disco → [Sysadmin](https://docs.google.com/document/d/1Vqnx6rYYz3pYUHXPTNcvDStk4iK35OlV-d-QlMhRgbg/edit#heading=h.y1arxvx31lxz)
- 24-dic: copias a Drive y fuera del servidor (disco del 82 al 62 %), PHP a 4 procesos → [Sysadmin](https://docs.google.com/document/d/1Vqnx6rYYz3pYUHXPTNcvDStk4iK35OlV-d-QlMhRgbg/edit#heading=h.qqljam4op2wg)
- 19-dic: base de datos a Drive cada 4 h con z4stack.
- 18-dic: copias y registros cerrados al público en nginx.
- 2-dic: hackeo por WP Rocket y restauración (WP Rocket, a 3.24.3) → [historial](https://docs.google.com/document/d/1_qWvjwbbAtdW3PzLUEmNSz7Z9YyG-mxzaHgrqzzg5Wo/edit#heading=h.jhf43wd0e8jh)
