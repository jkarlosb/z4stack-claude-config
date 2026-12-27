# Plan: vaciar el Cloud 2 de SiteGround (PROPUESTA, sin OK de Carlos; 27-dic-2026, 21:02)
Chat: «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34», https://claude.ai/code/session_01RiKWLo3Bhc24RzhDEugexb, id local b7894b34-f45c-54e1-8360-a54d11b91ebf. Tarea: `tarea-siteground-cloud2.md`.

## Vía
- **A (preferida):** que SiteGround mueva cada sitio entero (web, correo, DNS) de un Cloud al otro. Sin confirmar: su ayuda describe «Transfer Ownership» (ficheros, bases de datos, correo y SSL; 1 al día por cuenta de destino) solo hacia otro usuario: https://www.siteground.com/kb/can-transfer-ownership-website. Lo pregunta Carlos a su soporte.
- **B (si A no existe):** a mano, según Migraciones web → «Migración pasando por un dominio temporal» y «Mover una web… con acceso SSH».

## Orden (de menos a más riesgo)
1. yesosrubio.myz4.com (nadie la usa: es el ensayo). 2. equipate77.com. 3. yesosrubio.com. 4. clubagencias.com. 5. muriblat.com (DNS y correo en SiteGround; Kit sin firmar).
Todas movidas hacia el 8-ene-2027, para dejar las originales intactas dos semanas antes del 23-ene.

## Pasos por web (vía B)
1. Memoria del Cloud 2 (captura de Carlos), sumada a los 5,5 GB del Cloud 1. Copia de ficheros y base de datos fuera de la web.
2. Sitio nuevo en el Cloud 1 con dominio temporal y WordPress vacío, misma versión de PHP (Carlos o Nuria, en el panel); CA de Claude en ese sitio.
3. Copia en tubería entre los dos sitios, sin escribir en agent-hz498; sin copias de UpdraftPlus ni cachés. Importar la base de datos.
4. Probar con el dominio temporal: páginas (z4-web-paginas.py), panel, captcha. Con los avisos de correo apagados.
5. Corte: congelar la edición, última copia de la base de datos, cambiar el dominio principal, buzones, certificado, IP en Cloudflare (Carlos).
6. Después: formulario y correo (un envío), Analytics, cachés, licencias, monitor de Site24x7, cron, Z4 Servers e historial.
**Vuelta atrás:** volver a poner la IP 34.175.84.82; el original no se toca hasta cancelar. Si el dominio hay que quitarlo del sitio viejo para usarlo en el nuevo, la vuelta atrás incluye devolvérselo: por eso se ensaya con el cubicaje.

## Lo propio de cada una
- equipate77: cerrar pedidos durante el corte; buzones info@ (33 MB), no-reply@ y test-odoo@; MX en SiteGround.
- yesosrubio.com: formularios a direcciones de yesosrubio.com; correo en Google (no se toca); `www` va directo a la IP, sin Cloudflare.
- clubagencias: el usuario «Pedro» entra (22-dic): avisar antes, con texto que apruebe Carlos. Correo en IONOS. Cambio a mano en Essential Addons.
- muriblat: buzones info@ y no-reply@; DNS en ns1/ns2.siteground.net. A Tamy no se le escribe sin el OK de Aida o de Carlos.

## Riesgo principal: la memoria del Cloud 1
Caídas del 21, 24 y 26-dic, con Corner Salud (VIP) dentro. El 24-dic la memoria pasó de 5,5 a 8,5 GB de 9. Las cinco webs suman entre 4.900 y 9.000 peticiones al día que no son imágenes, CSS ni JS (registros del 24 al 27-dic; equipate77, unas 4.000). Memoria que gastan hoy en el Cloud 2: sin medir. Añadir RAM: +8 €/mes por GB.
- **Ya analizado (pendientes, bloques de las caídas y «Migrar…»):** el Cloud 1 trabaja en unos 5,5 GB de 9; las caídas del 21 y del 24-dic coincidieron con picos de bots (doncopion.es, POST al carrito; artesaniaarabar.es, GET a páginas), no con el uso normal; la del 26, sin causa. Carlos (22-dic): doncopion.es y Corner Salud salen del Cloud 1, sin prisa.
- **Consecuencia:** equipate77 y yesosrubio.com también llevan WooCommerce, el mismo punto de entrada que doncopion.es. Propuesta: poner en las dos, al moverlas, el freno `z4-carrito-solo-web.php` (código en `claude-config/doncopion-2020-hz427/scripts/`), probando antes una compra en equipate77. No frena los GET.
- Cancelar el Cloud 2 quita una de las opciones apuntadas para Corner Salud (pasarla al Cloud 2).

## Fuera del protocolo
| Qué dice | Qué se propone | Por qué |
|---|---|---|
| UpdraftPlus Migrator | Copia por SSH | Ya hay acceso, no hay que tocar plugins en la web viva |
| Quitar la nube de Cloudflare en el corte | Dejarla | No enseña la IP; el protocolo ya lo anota como mejora (22-dic) |
| Reinstalar iThemes/Solid | Conservarlo si funciona en la prueba | Mismo dominio y mismo proveedor |
| Configurar copias con Akeeba | Decidir aparte | En equipate77 Carlos decidió no rehacerlas (19-dic) |

## Leído de Migraciones web
Los apartados de SiteGround, back office sin SSH, SSH, pasos finales, licencias y DigitalOcean a SiteGround. No leídos: Docker/z4stack, staging, cambio de dominio (solo licencias y pasos finales), PrestaShop y Joomla. Documentos enlazados: ninguno leído todavía; antes de la vía B, los de SiteGround y el de correo.
