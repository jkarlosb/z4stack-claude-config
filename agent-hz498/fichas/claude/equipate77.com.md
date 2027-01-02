# Ficha: equipate77.com
<!-- z4-ficha (lo leen los hooks)
nombres: equipate77.com, equipate77, equipate 77
ssh: equipate77-hz487, equipate77-viejo-hz487
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 31-dic-2026, 10:26 (prueba de Nuria y ManageWP); servidor y correo, 30-dic, 17:13; lo demás, 27-dic.

## Qué es
- Tienda WooCommerce propia de Z4, sin gestión y en venta (Carlos, 20-dic-2026). La tienda sigue abierta aunque el cartel diga que está cerrada: no se toca. Prioridad 470 en Z4 Servers.

## Documentos
- [Documentación interna - Equipate77](https://docs.google.com/document/d/1KpKBSMr_UqlEKc6_culOfQRO62jXe3toi6A-1R-_gAM/edit) (historial) · [Cómo venderla o sacarle partido](https://docs.google.com/document/d/1jIDHDIdz4_zJvjxr_ixGKCLamNmArP1ON1ax38yAmUc/edit)

## Servidor y acceso
- **SiteGround Cloud 1 (`c121554.sgvps.net`, 34.175.236.67) desde el 30-dic-2026, 16:57**, usuario `u48-zdeu0zznkawm`, alias `equipate77-hz487` (el nombre clave de Z4 Servers; hasta el 31-dic-2026 se llamó `equipate77-nuevo-hz508`), carpeta `~/www/equipate77.com/public_html`. Let's Encrypt hasta el 30-mar-2027.
- Sitio viejo (Cloud 2, 34.175.84.82, alias `equipate77-viejo-hz487` desde el 31-dic-2026; antes era `equipate77-hz487`, **que ahora entra en el sitio en uso**; ahora `equipate77-viejo.z4st.com`): **apagado desde el 30-dic, 18:26** (`public_html.apagada-20261230`; se enciende con el `mv` contrario), es la vuelta atrás. No borrar sin OK de Carlos.
- Entrada: principal `web-sg-todas` de la CA, llave `z4-siteground-ca`. Cloudflare delante. Desde el 2-ene-2027, `equipate77-hz487` solo entra con esa firma vigente; `equipate77-viejo-hz487` sigue con la llave fija.
- Correo en SiteGround, sitio nuevo: info@ y no-reply@ (cuentas) y pedidos@ (solo reenvío) van a **info+equipate77@z4studios.com** (Carlos, 30-dic). La web envía con WP Mail SMTP por c121554.sgvps.net, 465, con no-reply@. El formulario de /contacto/ escribe a info@ y llega al equipo por la lista info@z4studios.com (envío real, 31-dic, 10:10). Los mensajes antiguos de info@ (33 MB) siguen en el sitio viejo, ya mirados por Nuria (31-dic). SPF y DKIM en Cloudflare, con los nombres automáticos de SiteGround. El antibots de SiteGround corta las peticiones con UA de navegador desde agent-hz498 (520): no es una caída.

- WordPress 7.2, PHP 8.2.37; 9,2 GB de web (7 de uploads) y 946 MB de base de datos (27-dic). Último pedido, 13-nov-2025. Solid avisa de software vulnerable (27-dic, sin mirar cuál).
- Administradores (30-dic, 17:45): Aida, z4studios (tech@) y z4studios_dd (design@). Solid avisa a los tres.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

- **ManageWP entra cada noche hacia las 03:02** y durante un minuto crea y borra `cloner.php` y `mwp_db/` en la raíz: es normal, no un hackeo (visto en los registros del 24 al 29-dic y en vivo el 30-dic-2026). Es su copia diaria, confirmada en su panel (31-dic): dice 02:02, una hora menos que el servidor.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
