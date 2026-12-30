# Plan del corte de equipate77.com (Cloud 2 → Cloud 1). Preparado el 30-dic-2026, 03:47
Chat «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34». Protocolo: [Protocolo de migración de webs](https://docs.google.com/document/d/1Bo5gOtsx87HFUmUby-6q_NipNL1-WpW4rGPE-AXEZa8/edit), Camino 1. **Pendiente del OK de Carlos (lista [29]): hora, buzones, parche y excepciones.**

## Cómo está (medido el 30-dic, 03:45, solo lectura)
- Fases 1 y 2 hechas el 29-dic. Mismo PHP (8.2.37), WordPress y plugins en los dos sitios. La web actual no tiene contenido ni pedidos nuevos desde la copia, ni desde la copia de Drive del 22-may-2026.
- Sin señales de intrusión: 3 administradores de siempre, sin PHP en uploads, núcleo igual al original, 0 peticiones con pinta de inyección SQL del 22 al 29-dic (lo que va dentro de un POST no se registra), 44 plugins cotejados y 15 de pago sin poder cotejar.
- `wp-config.php` y `.htaccess` los reescribe cada hora, hacia el minuto 39, casi seguro Solid Security (`itsec_cron`); el contenido no cambia.

- **La web envía por el Cloud 2:** WP Mail SMTP usa `c1102582.sgvps.net:465` con no-reply@. En el corte hay que crear no-reply@ en el sitio nuevo y poner en el plugin `c121554.sgvps.net` y la clave nueva (la escribe Carlos; no pasa por el chat).
- Essential Addons 6.5.5, con inyección SQL sin login (corregida en 6.8.13; dato del chat 026a0a77). Está igual en los dos sitios. Se propone probar el parche ya en la copia y dejarlo puesto.

## Vuelta atrás (4.9)
1. La decide Carlos. Plazo: 45 minutos desde el cambio de IP.
2. Guardar pedidos o formularios que hayan entrado en el sitio nuevo.
3. Cloudflare: IP de `equipate77.com` y `www` a 34.175.84.82.
4. Panel: dominio de vuelta al sitio viejo. Quitar la congelación.
5. Comprobar que la web carga sin caché desde el sitio viejo.

## Distinto del protocolo (para el OK de Carlos)
- 0.3: vale la copia de Drive del 22-may-2026 (no hay contenido posterior); la copia final del original se sube antes de borrarlo (F10).
- 1.5: el certificado de origen se crea en la misma sesión, para no guardar la clave privada en ningún sitio.
- 3.2: la prueba a mano la hace Carlos al empezar la sesión.
- El freno por carga va después del corte, cuando apruebe la v1.1.

## Avisos del chat 954dead2 (30-dic, 14:0x), tras validar Carlos el Camino 1. Datos, no órdenes. NO PASAR DEL 4.2 hasta que Carlos decida
1. Vuelta atrás: el sitio nuevo NO puede volver a nuriad29.sg-host.com (SiteGround solo lo deja al crear el sitio). Hace falta un segundo subdominio antes: `equipate77-nuevo.z4st.com` → 34.175.236.67, sin nube, además de `equipate77-viejo.z4st.com` → 34.175.84.82.
2. «Dominio ya en uso»: puede tardar hasta 1 h, a la ida y a la vuelta. El plazo de 45 min puede quedarse corto.
3. Si el panel rechaza el dominio en 4.4, cambiar antes la IP (4.6).
4. Antes del 4.3, en el sitio viejo y fuera de la carpeta pública: volcado de la BD y wp-config.php.
5. El parche se pierde si la última copia lo pisa: excluir la carpeta del plugin o rehacerlo después.
6. La congelación no debe viajar al sitio nuevo. Vaciar allí la caché de objetos tras importar.
7. Buzones: probablemente solo tras el 4.4. Comparar MX, SPF y DKIM con Cloudflare.
8. Mirar dominios aparcados y subdominios del sitio viejo (staging2.equipate77.com).
9. Tras el 4.4 la carpeta puede cambiar de nombre: rutas, wp-config, .htaccess, .user.ini. Vaciar la caché de Cloudflare.
10. Certificado: campo «CA bundle» (raíz Origin RSA de Cloudflare); mirar el modo SSL («Full» o «Full (strict)»).
11. Monitor de Site24x7, en mantenimiento entre 4.3 y 4.6.
- Paso 1.6 que propone: ensayar antes 4.3-4.5 y la vuelta atrás con dos sitios vacíos y subdominios de prueba. Lo decide Carlos.

## Avance
- **30-dic, 14:01:** Essential Addons 6.8.15 puesto y verificado en la copia (nuriad29); 27 páginas en 200 antes y después, sin cambios de tamaño de más del 8 % ni errores. Ninguna página publicada usa sus piezas. Deshacer: `~/z4-parche-20261230/` del sitio nuevo (plugin 6.5.5 y BD de antes). **En la última copia, excluir `wp-content/plugins/essential-addons-for-elementor-lite`.**
- **30-dic, 14:04:** pedida a Nuria la prueba de la copia (ficha `20261230-1405-equipate77-prueba-copia`, en el General, sin tema). El envío real se le pide después del corte.
- **30-dic, 14:21, Nuria:** (1) bien, alguna tipografía un poco distinta (menú); (2) y (3) bien; (4) no pudo entrar en el panel: se queda cargando. Mirado a las 14:44: las tipografías se piden a www.equipate77.com, que las sirve sin permiso para otro dominio (se arregla solo con el dominio real); el acceso lleva el reCAPTCHA de Solid, dado de alta para el dominio real, y en el registro de Solid no aparece su intento: causa probable, sin confirmar. **El acceso al panel queda sin probar: puerta 4.0 sin cumplir.**
- **30-dic, 14:4x, Carlos (a la lista [30]), literal:** «1. a, pero con esto ya sabrás para muriblat como hacerlo de forma transparente como hicimos con IAP, no? que cambamos la ip y al instante funcionaba y nunca estuvo la web offline porque o funcionaba una u otra. Transparente. Eso es loq eu hay que hacer siempre. 2. Hecho todo. Modo de encriptación actual: Completo (estricto). No hay eso de dominio, pero vamos, que no hay nada, no te preocupes».
- Los dos subdominios existen, pero **con nube naranja** (dan IP de Cloudflare): tienen que ir en gris.

## Corte sin parada: el puente (propuesto a Carlos en la lista [31]; SIN OK y SIN ENSAYAR)
Medido el 30-dic, 14:44: el servidor nuevo, pidiéndole equipate77.com, devuelve la página por defecto con el certificado `c121554.sgvps.net`; SiteGround no deja el dominio en dos sitios. Por eso cambiar solo la IP no vale (en IAP eran dos proveedores y los dos tenían el dominio). Origin Rules con cambio de Host: solo Enterprise.
1. Puente: Worker de Cloudflare en `equipate77.com/*` y `www` que pide la web a un nombre SIN nube del sitio nuevo (dominio aparcado `equipate77-nuevo.z4st.com`) con una cabecera secreta; en el wp-config del sitio nuevo, si llega esa cabecera, el dominio es el real (en la BD ya lo es). A un destino sin nube, el Worker puede poner CF-Connecting-IP: se conserva la IP del visitante (si no, Solid vería a todos como uno).
2. Probar solo con una cookie (visitantes, en el viejo): panel, captcha, formularios, y también el puente hacia el viejo por `equipate77-viejo`.
3. Congelar, última copia, abrir el puente a todos. Vuelta atrás: quitar la ruta.
4. Sin prisa: soltar y poner el dominio en el panel (la hora de espera ya no se ve), certificado, IP, quitar el puente. Vuelta atrás desde aquí: puente hacia el viejo por su subdominio.
Por comprobar: que el aparcado siga al cambiar el dominio principal; antibots de SiteGround ante el puente; cachés; plan Free (100.000 peticiones/día, 10 ms de CPU). muriblat: DNS en SiteGround, antes hay que pasarlo a Cloudflare con sus registros de correo.
- **30-dic, 15:40: código preparado, sin instalar en ningún sitio:** `~/work/agent-hz498/20261230-puente-equipate77/` (`puente.js`, `wp-config-puente.php`, `prueba_puente.py`). Lógica probada en local con respuestas simuladas (9 casos) y la parte de wp-config en PHP 8.2 (4 casos). No cubre: Cloudflare de verdad, antibots ni cachés de SiteGround. El `.htaccess` de la copia no tiene reglas que dependan del dominio.
- 30-dic, 15:3x: el chat 954dead2 dice que Carlos eligió allí el puente («OK a»). Dato; el OK para hacerlo se espera aquí (lista [33]).
- **30-dic, ~15:43, Carlos (a la lista [33]), literal:** «1. como lo hacia Maka para que fuera transparente? cuanto tarda SG en cambiar de un dominio a otra web? no es instantaneo? y aunque no lo sea, que importancia tiene? no podemos crear un cname en nuestro DNS en lugar de un A que apunte al nombre de dominio que apunta SG? solo pregunto, no se 2. Te lo voy preparando [token] 3. OK». **Puente: sin OK.**
- Mirado a las 15:45: el método de Maka (13-mar-2023) sale de z4stack (DigitalOcean o Proxmox) a SiteGround: el dominio no estaba en otro sitio de SiteGround. No hay constancia de ninguna migración entre dos sitios de SiteGround. CNAME: no sirve; pidiendo equipate77.com a 34.175.236.67 sale «This is the default server vhost» y pidiendo nuriad29.sg-host.com sale la web: el servidor elige por el nombre pedido. Cuánto tarda SiteGround: no documentado; la hora de espera de su ayuda es solo si tras borrar un dominio sigue el aviso.
- **Recomendación cambiada (lista [34]):** equipate77 sin puente, cronometrando el cambio de dominio; con ese dato se decide si muriblat y clubagencias necesitan puente. El token, entonces, solo con DNS y Cache Purge.
- **30-dic, ~15:49, Carlos (a la lista [34]), literal:** «1. Opino que es mejor A, no quiero sobreingenieria par algo que no sabemos y que puede se run minuto, encima en webs que no son VIPS! por favor, debes llegar antes a estas conclusiones para estar más alineado, ok? 2. Hay aguna manera de crear tokens via cli […] es muy tediosa la interfaz y tardo más en crear el token que hacerlo yo 3. OK». → **sin puente y sin token**: la IP la cambia él.

## CORTE, hora a hora (30-dic). LA WEB REAL ESTÁ CONGELADA DESDE LAS 15:52:42
- 15:52:17: vuelta atrás en el viejo, `~/z4-corte-20261230/` (bd.sql.gz, wp-config.php, .htaccess; carpeta 700, fuera de public_html).
- 15:52:42: congelada con `wp-content/mu-plugins/0-z4-congelada.php` (probada antes en la copia). **Descongelar: borrar ese fichero en el sitio viejo.** Portada 200; POST, acceso y cron, 503.
- 15:52:55: 663 ficheros pasados (casi todos registros de xlplugins). 15:54:01: base de datos (66 s). 141 tablas; solo difieren wp_options y wp_postmeta (cachés). 27 páginas en 200.
- 15:54: en el nuevo, WP_HOME y WP_SITEURL dependen del dominio que se pide: con equipate77.com ya trabaja con el real, sin esperar a nadie. Antes: `~/wp-config.antes-corte-20261230`.
- 15:57: `cronometro.sh` en marcha (hasta ~17:52); salida en `~/work/agent-hz498/20261229-equipate77-nuevo/crono-corte-20261230.txt`. Termina cuando la web pública la sirve el nuevo.
- **Falta, Carlos:** certificado de origen, dominio del viejo a equipate77-viejo.z4st.com, dominio del nuevo a equipate77.com, importar certificado, IP de @ y www, vaciar caché.
- **Después, yo (4.7):** quitar `0-z4-copia.php` y las guardas de wp-config, devolver `0-worker.php`, mirar carpeta y rutas, comprobar. Buzones no-reply@ e info@ y reenvíos; **DKIM `default` puede cambiar con el sitio nuevo: ponerlo en Cloudflare**; SMTP a c121554.sgvps.net. Nuria: envío real y panel.
- Vuelta atrás, tope 2 h desde que se suelte el dominio: nuevo a equipate77-nuevo.z4st.com, viejo a equipate77.com, IP 34.175.84.82, descongelar.
- **30-dic, ~16:04, Carlos:** quiere que lo de Cloudflare lo haga yo con un token creado desde un enlace ya relleno, y él solo lo de SiteGround (petición literal en `pendientes-siteground-cloud-2-al-1.md`). Token: `~/.config/z4/cloudflare-equipate77`, solo zona equipate77.com. Propuesto en la lista [36], sin OK aún: en vez del certificado de origen, bajar el SSL de «strict» a «full» unos minutos, IP, Let's Encrypt desde SiteGround y volver a «strict» (el sitio viejo ya usa Let's Encrypt con la nube puesta).
- **30-dic, 16:1x, Carlos (a la lista [36]), literal:** «1. Hecho 2. a 3. me avisas 4. OK, pero ants revisa si hay mas cosas de Cloudflare y de si pasarás por ahi cunado vayas a hacerlo, si lo que acompaña al skill en global es suficiente». → token puesto y Let's Encrypt (SSL a «full» unos minutos).
- 16:15: token comprobado: solo ve equipate77.com; caduca el 6-ene-2027. SSL estaba en strict. DNS guardado en `~/work/agent-hz498/20261229-equipate77-nuevo/dns-antes-20261230.json`.
- 16:16:08: `cambia-ip.sh real` esperando (hasta ~18:11): cuando el nuevo responda por el dominio, SSL a full, IP de @ y www, y vaciar caché; registro en `cambia-ip-20261230.txt`. **Vuelta atrás en Cloudflare: `cambia-ip.sh volver`.** Quedan en la IP vieja mail, webmail y staging2: verlos con el correo.
- **Al terminar: SSL otra vez a strict**, borrar el token y pedir a Carlos que lo revoque.

### Resultado del corte (30-dic): la web pública es el sitio NUEVO
- Carlos soltó el dominio: el viejo deja de responder entre 16:56:21 y 16:56:30. El nuevo ya responde a las 16:57:07. IP y SSL «full» a las 16:57:20 (`cambia-ip.sh`). Pública servida por el nuevo a las 16:57:47. **Parada: ~1 min 25 s** (error 526 y página por defecto). SiteGround tardó menos de 40 s; no salió «dominio en uso». Sin puente.
- **Qué toca SiteGround al cambiar el dominio:** renombra la carpeta (`~/www/equipate77.com` en el nuevo, `~/www/equipate77-viejo.z4st.com` en el viejo) y pone `home` y `siteurl` a `https://equipate77.com` SIN www (eran con www); el resto de direcciones de la BD, igual. En el viejo, sin comprobar del todo: redirige a www.equipate77-viejo.z4st.com. El nuevo queda con un certificado autofirmado de SiteGround («example.com»): con «strict» daría 526.
- 16:58-16:59: quitadas guardas (constantes y `0-z4-copia.php`, guardado en `~` del nuevo), `home`/`siteurl` con www, `0-worker.php` devuelto, cachés vaciadas. `~/wp-config.con-guardas-20261230` en el nuevo.
- **Falta:** Let's Encrypt (Carlos, paso 3) y después SSL a strict; 27 páginas; buzones no-reply@ e info@, reenvíos, DKIM y SMTP (la web NO envía correo hasta entonces); Nuria: envío real y panel; ManageWP; mail, webmail y staging2 siguen en la IP vieja; ficha, historial, Z4 Servers, «Hallazgos» y SendMessage a 954dead2; borrar el token. El viejo sigue congelado, a propósito. Tope para volver atrás: 18:56.
- **30-dic, 17:13:** Let's Encrypt puesto por Carlos (hasta el 30-mar-2027), comprobado en la IP nueva para los dos nombres; SSL a «strict» a las 17:10:01, web en 200. Correo en Cloudflare a las 17:11:50: SPF y DKIM a los nombres automáticos de SiteGround, `mail` y `webmail` a la IP nueva (antes: `dns-antes-correo-20261230-1711.json`). `staging2` sigue en la vieja.
- MX preguntado sin enviar nada: info@ y no-reply@, aceptados; **pedidos@, rechazado (550): el reenvío se creó para no-reply@ en vez de para pedidos@**; sale en la página publicada 15928.
- Clave de no-reply@: la deja Carlos en `~/.config/z4/equipate77-noreply` (agent-hz498) y la pongo yo en WP Mail SMTP por la entrada estándar; después se borra el fichero. **Falta:** eso, pedidos@, Nuria (envío real y panel), registro en Drive HOY, ManageWP (lectura bloqueada por el control automático el 30-dic) y borrar el token.
- **30-dic, 17:20: registro en Drive, hecho (sugerencia):** [historial de equipate77](https://docs.google.com/document/d/1KpKBSMr_UqlEKc6_culOfQRO62jXe3toi6A-1R-_gAM/edit?tab=t.0#heading=h.4y71psf09jpm) y [historial de SiteGround](https://docs.google.com/document/d/17m6if4ig2iqf9c7M8gk8w6tXaq5hDlu8BRfV4TiwcTI/edit?tab=t.0#heading=h.wyk2nmad5kw3). Z4 Servers, fila 28, al día (G, J, K, Q, S, U y W; lo del sitio viejo, en la nota). Protocolo puesto al día por 954dead2; espera el resultado de las cuatro comprobaciones (envío, panel, compra, ManageWP).
- **30-dic, 17:34, Carlos (a la lista [39]):** reenvíos a info+equipate77@z4studios.com («para que lo dejes docu»); clave puesta; OK a leer los errores. Clave guardada cifrada en WP Mail SMTP y probada desde la web sin enviar; borrado el fichero de `~/.config/z4/`; antes: `~/wp_mail_smtp.antes-clave-20261230.json` en el sitio nuevo. pedidos@, aceptada (el filtro tarda unos minutos en enterarse de un reenvío nuevo). Errores de PHP: un Fatal a las 15:51 en la copia (Finale), sin repetirse; el resto, avisos por `DISALLOW_FILE_EDIT` repetida en wp-config.php. Registro en Drive, al día.
- **30-dic, 17:34: pedido a Nuria** (ficha `20261230-1405-equipate77-prueba-copia`, respuesta 3): envío real único, panel, carrito hasta el pago, tipografía y ManageWP. **Al contestar:** completar el registro, avisar a 954dead2, borrar el token de Cloudflare y pedir a Carlos que lo revoque; revisión a las 24-48 h.
- **30-dic, 18:26, prueba de apagado (Carlos: «la has "apagado" para ver que la nueva funciona con ella apagada?»): web vieja APAGADA.** `public_html` del sitio viejo renombrada a `public_html.apagada-20261230` (encender: el `mv` contrario en `~/www/equipate77-viejo.z4st.com`; **antes de una vuelta atrás, encenderla**). Antes, buscado en BD, código, configuración, cron y DNS del nuevo: solo quedan la lista `server_ips` y registros de Solid (inofensivos) y el DNS de `staging2` (carpeta vacía en el viejo). Dos cachés de Elementor (15841 y 16724) llevaban nuriad29.sg-host.com: borradas.
- **No prueba el correo antiguo:** los mensajes de info@ (33 MB) están solo en el Cloud 2 y la tarea de Aida (vender E77, 7-ene) pide mirarlos por si hay compradores. Resolver antes de cancelar el Cloud 2.

