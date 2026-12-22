# Tarea: IAP migración - de Dinahosting a iap-hz512

Chat: «IAP migración - A.4/A.5 y camino al corte» · https://claude.ai/code/session_01RiKWLj9FD2AaQyWfEdUCg6 · `claude --resume 89990c12-1a1a-4ded-abb9-d52fc586d98d`. Creado: 21-dic-2026, 21:3x. Último «Qué necesito de ti» usado: [11].

## Objetivo y alcance
- Llevar www.internationalacademicprograms.es (IAP, VIP n.º 2) de Dinahosting a iap-hz512 con z4stack, sin perder leads. Este chat sigue hasta que esté migrada.
- Prisa: caídas del 18, 20 y 21-dic por el servidor compartido de Dinahosting. Esas caídas y el trato con Dinahosting los llevan su sesión y Carlos: no tocar.
- Fuera: nginx en z4studios-com-hz455 y PR.

## Aprobado por Carlos (antes de este chat; detalle en pendientes → «Migración de IAP a iap-hz512»)
- 13 y 14-dic: tres accesos de Claude; A.4/A.5 con él delante; traer a la rama de IAP solo lo general de prnoticias.com (bca4a12, 205551e, 9baadf4), sin unir a master.
- 15-dic: logs para la lectura, opción (a)+(b), primero aquí con el root de A.4/A.5; subir la rama, no antes de A.4/A.5.
- 21-dic: abrir esta tarea. Nada en servidores ni en la web sin plan y OK.

## Hecho
- 21-dic, 21:34-21:36: estado real de iap-hz512 comprobado en solo lectura; plan de A.4/A.5/A.9 escrito en `~/work/iap-hz512/20261210-1233-iap-migracion-z4stack/plan-a4-a5-20261221.md`. Nada cambiado en el servidor.

## Decisiones de Carlos (21-dic, 21:5x, qn1)
- **100 GB valen**: basta con que quede sitio para copiar los 33 GB. **Aviso por correo si la web se acerca a 45 GB** (tope contratado); solo avisar, nunca limitar. Hacerlo antes de cerrar esta tarea.
- Filtro de `z4-alta-logs.sh`: OK, hecho y con commit en claude-config; sin instalar.
- «Ciclo de vida web»: lo lleva él, no volver a preguntarlo.
- **Aún sin OK al plan.** Quiere verlo a alto nivel, con el protocolo que se usa y si se modifica o se crea uno. Piensa dar «vía libre reglas Z4»; **la IP en Cloudflare la cambia él**, y en ese momento la copia tiene que ser exactamente igual que la original.
- Ha dado acceso al original (SSH del panel abierto) y root en el nuevo (certificado hasta las 22:48 del 21-dic).

## Plan presentado (21-dic, espera OK)
`~/work/iap-hz512/20261210-1233-iap-migracion-z4stack/plan-migracion-iap-20261221.md` (bloques A a F); el detalle de SSH y firewall, en `plan-a4-a5-20261221.md`.
Protocolo (22-dic): uno solo, z4stack → «[Proto] deployment» → Opción 1; el cambio de IP, con Migraciones web → «Mover una web… con acceso SSH» → Producción. Carlos no quiere documento ni apartado específico.

## 22-dic (qn2 de Carlos)
- Protocolo nuevo: **NO** («quiero algo más genérico»). Plan: «Tiene buena pinta, de momento OK a la espera de que hagas un análisis nuevo por si hay mejoras». La frase de vía libre, aún no.
- Análisis hecho: apartado «Mejoras del 22-dic» del plan. Lo principal: el original es MariaDB 11.4.13 (el stack, MySQL 8.4.0); 483 redirecciones en `.htaccess`; certificado por DNS (TXT de Carlos); subidas a 20 MB; ensayo general cronometrado.
- Bloque A hecho (14:36-14:39, solo lectura): WordPress 7.2, núcleo intacto, PHP 8.3.38, 33 GB (32 de uploads), 174.183 ficheros, BD 1,6 GB en 80 tablas. Certificado `web-iap-dinahosting` hasta las 16:35 del 22-dic: `web-dina-cert.pub` y `ssh_dina` en la carpeta de la tarea.
- Leads: diciembre, 4 envíos, 3 con datos de Z4 (3, 18 y 19-dic); el último sin ellos, el 5-dic. Mismo periodo de 2025: 8.

## 22-dic, 14:4x-14:50 (qn3 y qn4 de Carlos)
- **Vía libre reglas Z4** al plan [3] (14:4x); la paró con «para» para recordar los puertos; la retoma al confirmar KVM y sesión.
- Certificado `root-iap` hasta las 17:42 del 22-dic. Alias de Carlos (akuario): `iap-hz512`. Su sesión SSH, abierta a las 14:47:44 (comprobado en el journal). KVM: hoy sin entrada en el journal.
- Hecho: `z4-logs` instalado y probado (deshacer: `rm /usr/local/sbin/z4-logs /etc/sudoers.d/z4-agent-logs`). Red sin tocar. En Dinahosting solo lectura; `rrsync` existe allí.
- Skill global de migraciones: la pide Carlos; enseñarle el texto antes de crearla.
- Contraseña de UpdraftPlus en Migraciones web: borrarla yo como sugerencia y pasarle el enlace para aceptarla.
- Google Ads de IAP: mirarlo ahora en otro chat, solo lectura; los arreglos en la web, después de la migración (OK de Carlos).

## 22-dic, 14:50-14:53: A.4/A.5 aplicado (Carlos: «lo hacemos sin eso», sin KVM; «cierra ya el 22 y probamos y me voy y te dejo vía libre»)
- SSH solo en 22512, ufw y DOCKER-USER activos, 2087 cerrado también en IPv6. Carlos entró por el 22512 a las 14:51:45. Copia y `vuelta.sh`/`vuelta-22.sh` en `/root/z4-copias/20261222-migracion/a4a5/`. Vuelta atrás automática cancelada a las 14:54 (Carlos confirmó: por el 22 no, por el 22512 sí).
- Alias de agent-hz498 en 22512 (copia `~/.ssh/config.bck-20261222-iap22512`).
- PHP: subidas a 20 MB. Rama de IAP: ad5cc7e, bc108a1 y b5399a0 (los tres cherry-picks), sin push.
- Migraciones web: la 1.ª contraseña, sugerencia enviada (`#heading=h.3t3vssk0jh75`); la 2.ª (`#heading=h.tdze495pvmx6`), enviada a las 15:10; las dos esperan que Carlos las acepte.
- No bloquear `ubuntu` hasta que Carlos pruebe la KVM.

## 22-dic, 14:54-14:58: VÍA LIBRE (Carlos: «via libre reglas z4!»; «las sugerencias al final») y A.9
- Límites: no congelar el original, no tocar Cloudflare, no bloquear `ubuntu` (espera a la KVM), no push. Certificados `root-iap` y `web-iap-dinahosting` hasta las 06:53 del 23-dic.
- Reiniciado dos veces. La 1.ª, nginx (`server`) no volvió: no atiende la parada, Docker lo mata (137) y lo marca parado a mano; con `unless-stopped` no arranca. Arreglado con `restart: always` (84cf88c); la 2.ª, los cuatro contenedores vuelven solos y puertos bien. **Puede pasar en los demás z4stack (PR incluida): decírselo a Carlos; no tocar.**

## 22-dic, 15:00-15:04: copia preparada y redirecciones
- **Error mío:** al reiniciar `web` a las 14:52, la imagen de WordPress puso su núcleo en `httpdocs` y su instalador quedó abierto a internet hasta las 15:01. Nadie entró (registro de nginx; BD con 0 tablas). Cerrado: 80 y 443 solo desde agent-hz498 y la IP de Carlos (143.131.253.12). **En el corte, reabrir:** copias `*.web-publica` en `/root/z4-copias/20261222-migracion/`.
- Llave temporal en Dinahosting (solo lectura, solo `www`, solo desde iap-hz512): quitarla al acabar = restaurar `~/.ssh/authorized_keys.z4-20261222`. Privada en iap-hz512, `/root/.ssh/z4-iap-origen`.
- Programado: ficheros a las 00:30 (iap-hz512, `z4-iap-copia.timer`, log `copia.log`, límite 06:30); BD a las 02:00, tras los ficheros (agent-hz498, `systemctl --user` `z4-iap-bd.timer`, `copia-bd.sh`, log `copia-bd.log`). La estructura (80 tablas) ya entra en MySQL 8.4.
- Redirecciones: `redirecciones/` (script, map y comparación). Puestas en `conf.d/z4-iap-redirecciones.conf` y `z4custom.d/main_server.location_root.conf` de iap-hz512; ninguna de las dos va en git. Ojo: el original tiene `/pt-br/` hacia el dominio sin barra final, redirección rota de origen.

## 22-dic, 15:05-15:11
- Redirecciones: las 479 rutas distintas (483 reglas, 4 repetidas), iguales al original. Terminado a las 15:59.
- Avisos de disco y de 40/45 GB instalados (`/etc/cron.d/z4-alertas`), probados; sin credencial no envían.
- Copias automáticas: servicio `backups` con `--profile backups`; se prueba con la BD real y se activa en el corte. Carpeta de Drive `1wxEmmucJgfyQG6U0FeLZoLhmsAYVdwOo`.
- **Error mío:** al leer `send-email.sh` salió en el chat, en base64, la clave de servidor@z4studios.es (está escrita en el repo de z4stack). No reproducirla; proponer cambiarla con plan.

## 22-dic, 16:17-16:18: copia adelantada (Carlos: «por qué no pruebas a hacer la copia ya?… si se cae me avisas»)
- Ficheros en marcha en iap-hz512 (`z4-iap-copia-dia.service`, 4.000 KB/s, `copia.log`). Al acabar, la BD (`copia-bd.sh no-esperar`). Los temporizadores de la noche siguen: harán una segunda pasada. **Si la web cae, avisar a Carlos y parar** (`systemctl stop z4-iap-copia-dia`).
- KVM: a Carlos le da «login incorrect», pero iap-hz512 no registra hoy ningún intento en consola (el 13-dic sí). Lo probable: es la KVM de otro servidor.
- Firewall de OVH, reglas nuevas según su guía: 0 autorizar TCP ESTABLISHED; 1, 2 y 3 autorizar TCP 22512, 80 y 443; 19 denegar TCP.

## Siguiente paso exacto
1. Al acabar las copias (aviso en este chat hacia las 02:30; certificados hasta las 06:53): comparar ficheros y BD; wp-config sin mostrarlo; pruebas; formulario; ensayo cronometrado; probar copia a Drive y su restauración. 2. Parar antes del corte.

## 22-dic, 15:56: respuestas de Carlos a [8]
- **NO** a cambiar la clave de `servidor@z4studios.es` y **NO** a mirar si nginx vuelve en los demás z4stack: no volver a preguntarlo.
- Hecho: credencial de avisos en iap-hz512 (prueba enviada a tech@, aceptada por el servidor de correo); skill `z4-migracion-web` creada y probada en una sesión nueva; puerto 22512 en Z4 Servers y en los CLAUDE.md. Las sugerencias de UpdraftPlus, aceptadas por Carlos.
- Mantener los datos al día (puertos, celdas de Z4 Servers) no se pregunta: «debemos tener tood bien actualizado».

## Tareas de Carlos (ya dichas; no volver a pedirlas hasta que hagan falta)
Firewall de OVH; probar la KVM (luego bloqueo `ubuntu`); abrir el chat de Google Ads; más adelante, TXT del certificado y push de la rama de IAP.

## Documentación en Drive
22-dic: iap-hz512 (entrada `#heading=h.nf5wzgtezi29` y línea «Red» en Configuración) e historial de IAP (sugerencia, arriba del todo). Z4 Servers, al día (C37, Q37 y R37).
