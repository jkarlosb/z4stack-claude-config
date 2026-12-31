# Ficha: alavelayachting.com
<!-- z4-ficha (lo leen los hooks)
nombres: alavelayachting.com, alavelayachting.es, alavelayachting.z4st.com, alavelayachting, alavela
ssh: alavelayachting-com-hz508, z4-alavelayachting-z4st-com-hz505
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 27-dic-2026, 20:46 (documentación, desde fuera y por dentro en solo lectura).

## Qué es
- Web nueva de Alavela Yachting S.L. hecha por Z4: WordPress, Elementor y WooCommerce. Kit Digital. **Cliente en conflicto** (29-oct-2026: «ejerceremos acciones conforme a derecho»); no se le escribe ni se le envía nada sin Carlos.
- La suya de siempre es alavelayachting.es, en su servidor (185.191.40.40; DNS y correo en IONOS), en uso (27-dic).

## Documentos
- [Servicio Web - Alavela Yachting / Nikolay](https://docs.google.com/document/d/1b4ny6tIYhmOkMmT35ZDgzY_jeTyMzzKbuNtCvGMdq6E/edit) · [Historial y ficha técnica](https://docs.google.com/document/d/1XsFfs13f0aIuQS2F53YcTVgaTX7lrXinaeRJb8uSreU/edit) · [Presencia Avanzada](https://docs.google.com/document/d/1ZuE9s2tzVDhNai5TqSe9blAfCu0gIpgr12yWS2bHvyo/edit)

## Servidor y acceso
- alavelayachting.com: SiteGround Cloud 1 (`c121554.sgvps.net`, 34.175.236.67), Cloudflare delante (27-dic).
- Entrada: principal `web-sg-todas` de la CA, llave `z4-siteground-ca`.

## Staging
- alavelayachting.z4st.com, en el Cloud 2 (`c1102582.sgvps.net`), en mantenimiento (27-dic). En el mismo Cloud hay un alavelayachting.es que es un WordPress vacío del 20-abr-2026, sin cuentas de correo (captura de Carlos, 27-dic) y sin acceso de Claude.

- Por dentro (27-dic): último cambio de contenido, 11-jun-2026; última entrada, 14-jul-2026, el día de la copia. La .com es más nueva (contenido hasta el 21-dic-2026): en el staging no hay nada posterior que se pierda. Nuria no lo necesita para las justificaciones (28-dic).
- **Kit Digital (Nuria, 28-dic):** subsanación de accesibilidad entregada el 21-dic; cobrada la fase I de Presencia Avanzada y de Gestión de Procesos; Sitio Web, en revisión; faltan las 3 justificaciones de la fase II (tope, 17-feb-2027). red.es revisa la .com.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos. Los formularios no se prueban (Nuria, 18-dic). Accesibilidad: `wp-content/mu-plugins/z4-accesibilidad.php`.
