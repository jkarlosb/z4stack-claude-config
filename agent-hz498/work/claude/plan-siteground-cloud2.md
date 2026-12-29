# Plan: vaciar el Cloud 2 de SiteGround (puesto al día el 27-dic-2026, 21:38: esqueleto de Maka y copia por SSH)
Chat: «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34», https://claude.ai/code/session_01RiKWLo3Bhc24RzhDEugexb, id local b7894b34-f45c-54e1-8360-a54d11b91ebf. Tarea: `tarea-siteground-cloud2.md`.

## Método: el esqueleto de Maka, con la copia por SSH
(Carlos, 27-dic: «lo ideal es hacerlo como lo hace él»; después, sobre si es lo mejor para Claude: «debes pensar si para ti es igual de eficiente o si crees que puedes mejorarlo. Lo que veas».) Cómo y por qué: `~/.claude/skills/z4-migracion-web/siteground.md`. UpdraftPlus queda de reserva.
- **Migraciones web → «Migración pasando por un dominio temporal [Mejor procedimiento]»** (Maka, 13-mar-2023; `#heading=h.3t3vssk0jh75`): sitio nuevo con dominio temporal, UpdraftPlus Pro con Migrator, restaurar sin `wp-config.php`, probar, «Cambiar dominio principal», IP, certificado y sustitución de URLs. La web no se cae y el original queda intacto.
- Última vez: el propio Maka llevó yesosrubio.com al Cloud 2 el 3-mar-2026 restaurando la copia de UpdraftPlus (historial de Yesos Rubio).
- **Otra vía, apuntada por Maka el 30-may-2025** (documento Siteground → «Migración de webs de cloud a gogeek…»): el soporte de SG pasaba gratis las webs del Cloud 2 a GoGeek. Pega, según él: la web está caída desde que la mueven hasta que se cambia la IP; una por día. Sin constancia de que se hiciera (calcaolowcost.es se fue a Dinahosting el 10-jun-2025). No es para clubagencias. Reserva, si el método de Maka falla.
- Correo, según EMAILS → «Migración con thunderbird (recomendado 2023 - sobretodo de SG a SG)» y Servidores → 06/10/2023: los buzones no viajan; servidor nuevo `c121554.sgvps.net`. Afecta a equipate77 y muriblat. Crear buzones y copiar mensajes ANTES de cambiar los MX.

- **Respuesta del asistente de SiteGround (la pasó Carlos el 27-dic, 22:4x; es su IA y remite a un representante):** no hay opción documentada en el panel para mover sitios entre los dos Clouds; «Transferir la propiedad» no sirve; su traslado manual no garantiza buzones, DNS ni certificados y puede tardar 5 días laborables. El dominio no puede apuntar a los dos a la vez. Aconseja **no crear ni tocar la zona DNS del dominio en el segundo Cloud sin plan de conmutación** (importa en muriblat, con DNS y correo allí, y en el correo de equipate77) y cuenta hasta 72 h de propagación. No aclara lo del ensayo: buzones al cambiar el dominio, duración del corte y vuelta atrás.

## Orden (de menos a más riesgo)
**Desde el 29-dic (Carlos): el ensayo es equipate77.com (es de Z4, sin cliente) y las dos de Yesos Rubio van las últimas, si es que se mueven.** Orden propuesto, por confirmar: 1. equipate77.com. 2. muriblat.com (DNS y correo en SiteGround; Kit sin firmar). 3. clubagencias.com. 4. yesosrubio.com y yesosrubio.myz4.com, o solo su copia en Drive.
(Antes, 27-dic: cubicaje de ensayo, equipate77, yesosrubio.com, clubagencias y muriblat.)
Todas movidas hacia el 8-ene-2027, para dejar las originales intactas dos semanas antes del 23-ene.

## Pasos por web
1. Memoria: escalado automático del Cloud 1 decidido (abajo). Copia de ficheros y base de datos fuera de la web.
2. Sitio nuevo en el Cloud 1 con dominio temporal y WordPress vacío, misma versión de PHP; CA de Claude en ese sitio (Carlos o Nuria, en el panel). Y un subdominio nuestro (`xxx.z4st.com`) preparado para el sitio viejo: SiteGround solo deja elegir un dominio temporal suyo al crear un sitio, no al cambiarle el dominio.
3. Copia por SSH de sitio a sitio, sin escribir en agent-hz498, de noche y de una en una; la base de datos conserva el dominio real y el `wp-config.php` nuevo lleva `WP_HOME`/`WP_SITEURL` temporales. Comparar ficheros y filas.
4. Probar con el dominio temporal: páginas (z4-web-paginas.py), panel, captcha. Sin correos, sin cron y sin indexar.
5. Corte: congelar la edición, última copia de la base de datos y de lo cambiado, soltar el dominio en el sitio viejo y ponerlo en el nuevo, buzones, certificado, HTTPS forzado, IP en Cloudflare (Carlos).
6. Después: formulario y correo (un envío), Analytics, cachés, licencias, monitor de Site24x7, cron, Z4 Servers e historial.
**Vuelta atrás:** volver a poner la IP 34.175.84.82; el original no se toca hasta cancelar. Si el dominio hay que quitarlo del sitio viejo para usarlo en el nuevo, la vuelta atrás incluye devolvérselo: por eso se ensaya antes con equipate77. El ensayo aclara además qué pasa con los buzones del sitio viejo y cuánto dura el corte: SiteGround no lo documenta.

## Lo propio de cada una
- equipate77: cerrar pedidos durante el corte; buzones info@ (33 MB), no-reply@ y test-odoo@; MX en SiteGround.
- yesosrubio.com: formularios a direcciones de yesosrubio.com; correo en Google (no se toca); `www` va directo a la IP, sin Cloudflare.
- clubagencias: **sagrada (Carlos, 27-dic): es de PR; Pedro y Lucas entran de vez en cuando; un corte de 1 h no es problema, pero bien hecha.** Va cuando el método ya haya salido bien en tres webs; avisar antes a los dos, con texto que apruebe Carlos. Correo en IONOS. Cambio a mano en Essential Addons.
- muriblat: buzones info@ y no-reply@; DNS en ns1/ns2.siteground.net. A Tamy no se le escribe sin el OK de Aida o de Carlos.

## Riesgo principal: la memoria del Cloud 1
Caídas del 21, 24 y 26-dic, con Corner Salud (VIP) dentro. El 24-dic la memoria pasó de 5,5 a 8,5 GB de 9. Las cinco webs suman entre 4.900 y 9.000 peticiones al día que no son imágenes, CSS ni JS (registros del 24 al 27-dic; equipate77, unas 4.000). Memoria real en el Cloud 2, último mes: 0,7-2,5 GB; en el Cloud 1, 1,4-6,6 de 9 (leído en gráficas, que suavizan los picos). **Propuesta: activar en el Cloud 1 el escalado automático de RAM, de 1 en 1 GB y con máximo 11 GB** (el ajuste de Maka de may-2023); está inactivo (21-dic); 8 €/mes por GB, salta al 75 % de la última unidad, no del total (29-dic, https://www.siteground.com/kb/can-set-cloud-account-autoscale-cpu-ram-resources): con 9 GB, quizá hacia 8,75, así que el pico del 24-dic (8,5) puede que no lo hubiera activado; dura un mes. Bajar antes los límites por defecto (40 núcleos y 130 GB).
- **Ya analizado (pendientes, bloques de las caídas y «Migrar…»):** el Cloud 1 trabaja en unos 5,5 GB de 9; las caídas del 21 y del 24-dic coincidieron con picos de bots (doncopion.es, POST al carrito; artesaniaarabar.es, GET a páginas), no con el uso normal; la del 26, sin causa. Carlos (22-dic): doncopion.es y Corner Salud salen del Cloud 1, sin prisa.
- **Consecuencia:** equipate77 y yesosrubio.com también llevan WooCommerce, el mismo punto de entrada que doncopion.es. Propuesta: poner en las dos, al moverlas, el freno `z4-carrito-solo-web.php` (código en `claude-config/doncopion-2020-hz427/scripts/`), probando antes una compra en equipate77. No frena los GET.
- **Freno por carga, aprobado para este plan (Carlos, 28-dic, 01:04, en el chat tg-20261224-0157-caida-corner-salud · a39f6ebf; comprobado en su transcript):** «Ok, pero recuerda que cuando entreguemos la web a yesos, hay que quitar ese mu-plugin. Es más si se peude hacer con cloudflare en Yesos mejor, ya me dices». Es `z4-freno-carga.php` (skill `z4-bots-web`, leerla antes), en equipate77 y yesosrubio.com al moverlas, midiendo antes y después y con OK web a web.
  - **yesosrubio.com: con Cloudflare, sin mu-plugin (Carlos, 28-dic, 01:3x, mismo chat: «a. Lo miro mañana lo de CF»).** En el corte: nube naranja en `www` y una regla que pida la comprobación a las visitas desde centros de datos (Hetzner, OVH, DigitalOcean, Contabo), dejando pasar bots verificados, 54.38.78.60 y Site24x7. La zona está en la cuenta de Cloudflare `tech@` (Carlos, 29-dic). Nada que quitar al entregar la web.
  - **equipate77: con el freno por carga; excluir su página de acceso y la URL que vigile Site24x7** (en artesaniaarabar.es rechazaba las ráfagas del monitor). Usar la versión corregida (`~/work/agent-hz498/20261224-caida-cloud1-sg/z4-freno-carga-v1.1.php`), cuando Carlos la apruebe en ese chat. Si lleva además la regla de Cloudflare, sin decidir.
  - El otro freno (`z4-carrito-solo-web.php`) sigue sin OK de Carlos.
- Cancelar el Cloud 2 quita una de las opciones apuntadas para Corner Salud (pasarla al Cloud 2).

## Fuera del protocolo
| Qué dice | Qué se propone | Por qué |
|---|---|---|
| UpdraftPlus Migrator | Copia por SSH; UpdraftPlus, de reserva | No instala nada en la web viva, no pasa por PHP ni gasta memoria del Cloud y se comprueba fichero a fichero |
| Sustituir las URLs del dominio temporal | No hace falta | La base de datos conserva siempre el dominio real |
| Quitar la nube de Cloudflare en el corte | Dejarla | No enseña la IP; el protocolo ya lo anota como mejora (22-dic) |
| Reinstalar iThemes/Solid | Conservarlo si funciona en la prueba | Mismo dominio y mismo proveedor |
| Configurar copias con Akeeba | Decidir aparte | En equipate77 Carlos decidió no rehacerlas (19-dic) |

## Leído
Migraciones web: SiteGround, back office sin SSH, SSH, pasos finales, licencias y DigitalOcean a SiteGround. Siteground: migración, GoGeek, historial e información del Cloud. Servidores & Cloud Computing: Cloud contratado e historial de SG. EMAILS: pasos genéricos y Thunderbird. Enteros: «Migrar de IONOS a SiteGround» (Yago, plugin Migrate Guru) y «Migración imagen Digital Ocean hacia SiteGround» (a mano, por SSH). No leídos: Docker/z4stack, staging, PrestaShop y Joomla.
