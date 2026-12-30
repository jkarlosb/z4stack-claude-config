# Ficha: equipate77.com
<!-- z4-ficha (lo leen los hooks)
nombres: equipate77.com, equipate77, equipate 77
ssh: equipate77-hz487, equipate77-nuevo-hz508
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 27-dic-2026, 20:46 (documentación, desde fuera y por dentro en solo lectura).

## Qué es
- Tienda WooCommerce propia de Z4, sin gestión y en venta (Carlos, 20-dic-2026). La tienda sigue abierta aunque el cartel diga que está cerrada: no se toca. Prioridad 470 en Z4 Servers.

## Documentos
- [Documentación interna - Equipate77](https://docs.google.com/document/d/1KpKBSMr_UqlEKc6_culOfQRO62jXe3toi6A-1R-_gAM/edit) (historial) · [Cómo venderla o sacarle partido](https://docs.google.com/document/d/1jIDHDIdz4_zJvjxr_ixGKCLamNmArP1ON1ax38yAmUc/edit)

## Servidor y acceso
- SiteGround Cloud 2 (`c1102582.sgvps.net`, 34.175.84.82). Pasa al Cloud 1 antes del 23-ene-2027: `~/work/.claude/tarea-siteground-cloud2.md`.
- **Sitio nuevo (ensayo, creado por Carlos el 29-dic-2026):** `nuriad29.sg-host.com`, Cloud 1 (`c121554.sgvps.net`, 34.175.236.67), usuario `u48-zdeu0zznkawm`, alias `equipate77-nuevo-hz508`; PHP 8.2.37. Desde el 29-dic, 18:10, tiene la copia completa de la web, con guardas (sin correos, sin cron, dominio temporal). **No es una «nuriad» de las que sobran: no borrar.**
- Entrada: principal `web-sg-todas` de la CA, llave `z4-siteground-ca`. Cloudflare delante.
- Correo en SiteGround: cuentas info@ (33 MB), no-reply@ y test-odoo@; pedidos@ no es una cuenta (captura de Carlos, 27-dic). El antibots de SiteGround corta las peticiones con UA de navegador desde agent-hz498 (520): no es una caída.

- WordPress 7.2, PHP 8.2.37; 9,2 GB de web (7 de uploads) y 946 MB de base de datos (27-dic). Último pedido, 13-nov-2025. Solid avisa de software vulnerable (27-dic, sin mirar cuál).

## Copias
- Última completa buena en Drive: 22-may-2026 (9,6 GB). Akeeba ya no sube copias y no se rehacen (Carlos, 19-dic).

- **ManageWP entra cada noche hacia las 03:02** y durante un minuto crea y borra `cloner.php` y `mwp_db/` en la raíz: es normal, no un hackeo (visto en los registros del 24 al 29-dic y en vivo el 30-dic-2026). Parece su copia diaria; sin confirmar en su panel.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
