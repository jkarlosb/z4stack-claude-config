# Tarea: IAP migración - de Dinahosting a iap-hz512

Chat: «IAP migración - A.4/A.5 y camino al corte» · https://claude.ai/code/session_01RiKWLj9FD2AaQyWfEdUCg6 · `claude --resume 89990c12-1a1a-4ded-abb9-d52fc586d98d`. Creado: 21-dic. Último «Qué necesito de ti» usado: [36]; última letra de bloque: B.
Formato: leer ~/.claude/output-styles/z4-formato.md tras compactar (bloque acaba en «→ Punto N»). Reglas 2-ene: global, ★ «Plan, rodaje», A «Consigliere» y D; z4-google-docs, 4 piezas e índice en lote. Subagentes, con `ulimit -v 1200000`

## Objetivo y alcance
- Llevar www.internationalacademicprograms.es (IAP, VIP n.º 2) de Dinahosting a iap-hz512 con z4stack, sin perder leads. Este chat sigue hasta que esté migrada.
- Prisa: caídas del 18, 20 y 21-dic por el servidor compartido de Dinahosting. Esas caídas y el trato con Dinahosting los llevan su sesión y Carlos: no tocar.
- Fuera: nginx en z4studios-com-hz455 y PR.

## Aprobado por Carlos (antes de este chat; detalle en pendientes → «Migración de IAP a iap-hz512»)
- 13 y 14-dic: tres accesos de Claude; traer a la rama de IAP solo lo general de prnoticias.com, sin unir a master.
- 15-dic: logs para la lectura, opción (a)+(b), primero aquí con el root de A.4/A.5; subir la rama, no antes de A.4/A.5.

## Decisiones de Carlos (21-dic, 21:5x, qn1)
- **100 GB valen**: basta con que quede sitio para copiar los 33 GB. **Aviso por correo si la web se acerca a 45 GB** (tope contratado); solo avisar, nunca limitar. Hecho el 22-dic.
- «Ciclo de vida web»: lo lleva él, no volver a preguntarlo.
- **La IP en Cloudflare la cambia él**, y en ese momento la copia tiene que ser exactamente igual que la original.
- Accesos: `ssh_dina` y `iap-hz512-root`; `servidores.md` y `edicion-directa.md`.

## Plan (aprobado con la vía libre)
`~/work/iap-hz512/20261210-1233-iap-migracion-z4stack/plan-migracion-iap-20261221.md` (bloques A a F); el detalle de SSH y firewall, en `plan-a4-a5-20261221.md`.
Protocolo (22-dic): uno solo, z4stack → «[Proto] deployment» → Opción 1; el cambio de IP, con Migraciones web → «Mover una web… con acceso SSH» → Producción. Carlos no quiere documento ni apartado específico.

## 22-dic (qn2 de Carlos)
- Protocolo nuevo: **NO** («quiero algo más genérico»).
- Análisis hecho: apartado «Mejoras del 22-dic» del plan (MariaDB 11.4 → MySQL 8.4, 483 redirecciones, certificado por DNS).
- Bloque A hecho: WordPress 7.2, PHP 8.3.38, 33 GB, BD 1,6 GB en 80 tablas. `web-dina-cert.pub` y `ssh_dina`, en la carpeta de la tarea.

## 22-dic, 14:4x-14:50 (qn3 y qn4 de Carlos)
- **Vía libre reglas Z4** al plan [3] (14:4x); la paró con «para» para recordar los puertos; la retoma al confirmar KVM y sesión.
- Hecho: `z4-logs` instalado (deshacer: `rm /usr/local/sbin/z4-logs /etc/sudoers.d/z4-agent-logs`).

## 22-dic, 14:50-14:53: A.4/A.5 aplicado (Carlos: «lo hacemos sin eso», sin KVM; «cierra ya el 22 y probamos y me voy y te dejo vía libre»)
- SSH solo en 22512, ufw y DOCKER-USER activos, 2087 cerrado también en IPv6. Carlos entró por el 22512 a las 14:51:45. Copia y `vuelta.sh`/`vuelta-22.sh` en `/root/z4-copias/20261222-migracion/a4a5/`.
- Rama de IAP: ad5cc7e, bc108a1 y b5399a0, sin push.

## 22-dic, 14:54-14:58: VÍA LIBRE (Carlos: «via libre reglas z4!»; «las sugerencias al final») y A.9
- Límites: no congelar el original, no tocar Cloudflare, no push. Certificados `root-iap` y `web-iap-dinahosting` hasta las 06:53 del 23-dic.
- Reiniciado dos veces: nginx no volvía con `unless-stopped`; arreglado con `restart: always` (84cf88c).

## 22-dic, 15:00-15:04: copia preparada y redirecciones
- 80 y 443 solo desde agent-hz498 y la IP de Carlos (143.131.253.12). **En el corte, reabrir:** copias `*.web-publica` en `/root/z4-copias/20261222-migracion/`.
- Llave temporal en Dinahosting: quitada el 23-dic. Privada en iap-hz512, `/root/.ssh/z4-iap-origen`.
- Redirecciones: `redirecciones/` (script, map y comparación). Puestas en `conf.d/z4-iap-redirecciones.conf` y `z4custom.d/main_server.location_root.conf` de iap-hz512; ninguna de las dos va en git. Ojo: el original tiene `/pt-br/` hacia el dominio sin barra final, redirección rota de origen.

## 22-dic, 15:05-15:11
- Redirecciones: 479 rutas iguales. Avisos de disco y de 40/45 GB en `/etc/cron.d/z4-alertas`. Copias automáticas: `--profile backups`, se activan en el corte.

## 22-dic, 16:17-16:18: copia adelantada (Carlos: «por qué no pruebas a hacer la copia ya?… si se cae me avisas»)
- Copia de ficheros de 16:17 a 18:35, sin pausas. **Si la web cae durante una copia, parar y avisar a Carlos.**
- **Firewall de OVH: manda el Protocolo de alta (A.5 y B), con SYN:** 0, 1 y 2 Permit TCP 22512, 80 y 443, SYN; 19 Deny TCP, SYN. Las de [11] (guía de OVH) eran un error mío. KVM: Carlos entró a las 17:13 (antes probaba iap-hz511); `ubuntu`, bloqueado a las 17:20 (copia y DESHACER en `/root/z4-baja-ubuntu-*`).
- **Carlos (17:38, qn12): valen a-h.** `restart: always` se queda, sin proponerlo. **Todo lo que haga va al historial y lo que no sea del protocolo, remarcado** (iap-hz512 → «Qué se ha hecho distinto del protocolo», `#heading=h.p7hjbo63wqhg`: ampliarlo con cada cambio). Notas y sugerencias (a, c, f) puestas en Protocolo de alta, z4stack y Migraciones web. Regla en el global (E) y en la skill.
- Firewall de OVH: hecho (0, 1, 2 y DENY en la 19).

## 22-dic, 18:35-19:10: copia hecha y comprobada
- Ficheros iguales (173.605, 33.817.038.358 bytes, 0 diferencias); BD, 80 tablas (57 s), solo cambian contadores y temporales. `wp-config.php` con la BD nueva y permisos puestos. Carga bien; caché de WP Rocket activa.
- Correo desde el servidor nuevo: aceptado (a tech+test221226@). Formulario: reCAPTCHA v3 rechaza el navegador automático; lo envía Carlos.
- Copias a Drive: BD (`db.dump-20261222-185131.tgz`), restaurada y comparada; ficheros (`httpdocs-20261222-185541.gz`), leída entera a las 20:33 y completa. Error mío (20:1x): el registro de Docker llenó el disco; resuelto, skill `z4-copia-drive` (a7d7624).
- 202 páginas comparadas, iguales. **Ensayo (19:34): 70 s de datos, 110 con comprobaciones** (`ensayo-corte.sh`, repetible). Documentado en iap-hz512.

## Siguiente paso exacto
**Carlos (20:4x, qn16): cortar YA, hoy; el formulario con Borja, mañana por la mañana; OK a los cuatro cambios fuera del protocolo; corregidos la redirección (9f3a81c) y el `.env`.**
**CORTE HECHO (22-dic).** Dinahosting congelado a las 20:56; 388 leads iguales; luz verde a las 21:00; IP cambiada por Carlos (~21:03) y caché purgada (~21:04); último envío a Dinahosting a las 21:05:12 (mío); ningún envío de visitantes rechazado. `FILTER_CLOUDFLARE_IPS=true` a las 21:07 (3 s sin servicio). **Vuelta atrás: 82.98.171.236** (A de dominio y www, con nube) y `congelar.sh quitar`; con el filtro, la IP directa da 403. Hecho a las 21:21: cron, certificado con renovación automática, copias encendidas, monitor UP (tarea de la caída, cerrada por su sesión), 202 páginas bien, documentado (iap-hz512 `#heading=h.eqx3vbrp1nce`; historial de IAP `#heading=h.s4roic31quyc`, sugerencia; tres notas en z4stack, sugerencias).
**Avisadas Aida y Nuria a las 21:23** (tema «IAP · Probar la web tras la migración [id: 1049]», tarea `20261222-2123-iap-probar-web`; las respuestas llegan a este chat; Zentralita se llama «[*] Zentralita» en `SendMessage`). Nuria (21:37): todo bien, en invitado y en móvil. 7.385 imágenes de las 202 páginas: faltan 3 y tampoco están en la original. **Copias automáticas, bien: BD (23-dic) y ficheros (2-ene).** **Carlos (23-dic):** la falsa caída no se marca en Site24x7; regla del contenido, en el global. **Aida (23-dic, 11:09): Medios y borradores, bien; le dirá a Borja la errata.** **Falta:** (1) y (2) hechos el 23-dic: Elementor (Nuria, 14:54) y **formulario real de Carlos (16:35): lead 389 en la BD, correo a Carlos y a Borja; documentado. A Borja no se le avisa de pruebas** (regla en `z4-respuestas-clientes`). Google Ads recibió el aviso a las 16:35:34 (leído por API). **Carlos (23-dic): ningún otro envío de prueba hasta dentro de 3 o 4 días (desde el 28-dic).** (3) Llave temporal de Dinahosting, quitada (23-dic, 17:11); falta borrar `/root/.ssh/z4-iap-origen` con el próximo root. WAF Edit del token: **se queda** (Carlos), y cada uso, con su OK. **(4) ERROR MÍO: la clave del captcha (`YE1f` → `2CTg`, aprobada el 22-dic para antes del corte) no se cambió;** **el 28-dic no se hizo (29-dic: sigue `YE1f`); nueva fecha, en [36]**; con Carlos y un solo envío; mirar antes cómo está puesta en Forminator y Solid y guardar la anterior. (5) **Baja de Dinahosting: plan [33] con OK; falta la captura de Nuria; eliminar, 7-ene con OK final** (pendientes). (6) Servicios contratados; Z4 Servers; push (Carlos).
## 22-dic, 15:56: respuestas de Carlos a [8]
- **NO** a cambiar la clave de `servidor@z4studios.es` (salió en el chat: no reproducirla) y **NO** a mirar si nginx vuelve en los demás z4stack: no volver a preguntarlo.
- Hecho: credencial de avisos en iap-hz512 (prueba enviada a tech@, aceptada por el servidor de correo); skill `z4-migracion-web` creada y probada en una sesión nueva; puerto 22512 en Z4 Servers y en los CLAUDE.md. Las sugerencias de UpdraftPlus, aceptadas por Carlos.
- Mantener los datos al día no se pregunta.

## Tareas de Carlos (ya dichas; no volver a pedirlas)
Push de la rama de IAP.

## Documentación en Drive
22-dic: iap-hz512 (entrada `#heading=h.nf5wzgtezi29` y línea «Red» en Configuración) e historial de IAP (sugerencia, arriba del todo). Z4 Servers, al día (C37, Q37 y R37).
