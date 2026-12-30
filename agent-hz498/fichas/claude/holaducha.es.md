# Ficha: holaducha.es
<!-- z4-ficha (lo leen los hooks)
nombres: holaducha.es, holaducha.com, holaducha, hola ducha
ssh: holaducha-es-hz456
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 30-dic-2026, 20:39 (por dentro, en solo lectura).

## Qué es
- Web de empresa en WordPress (Elementor Pro, tema con plantillas de Astra). Con mantenimiento. holaducha.com redirige a la .es (documento, 2022).
- WordPress 6.9.12 desde el 23-nov-2026; SiteGround aplica los parches de su rama. PHP 8.2.37 (30-dic).

## Documentos
- [Servicio Web - Hola Ducha](https://docs.google.com/document/d/1N9vF0TO51-ChfKXEU2eQ64i1fOE0r4XdxgNODBIUkIw/edit): historial y correo. Último mantenimiento apuntado: el de Maka con capturas del 9-dic-2025.

## Servidor y acceso
- SiteGround Cloud 1 (`c121554`), usuario `u18-hwhbzrxvt7qo`, web en `~/www/holaducha.es/public_html`. **Solo admite el certificado `web-holaducha`**, no `web-sg-todas`; llave `z4-siteground-ca`.
- Copias: Akeeba a Drive cada día, base de datos e incremental (visto el 30-dic).

## Cómo está (30-dic)
- **Tareas programadas de WordPress paradas desde el 9-jun-2025** por `wp-content/object-cache.php` sobrante (igual que en Decoflor y NoroesteSalud). Sin arreglar: espera OK de Carlos. Riesgos ya mirados: papelera vacía, el registro de actividad no se poda y los informes van a tech@.
- Administradores: tech@, design@, alain@ y alejandro@. Los dos últimos ya no están en el equipo: espera OK de Carlos.
- `wp-config-backup.php` (2023) en la carpeta pública: espera OK para moverlo fuera.
- La caché de SiteGround puede enseñar páginas de hace semanas: para mirar algo desde fuera, añadir `?z4=<número>`.
- Captcha v3 en los formularios y en el acceso; etiqueta GTM-TJWJRSW (dic-2025).

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
