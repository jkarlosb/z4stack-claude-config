# Ficha: smarttvnoticias.com
<!-- z4-ficha (lo leen los hooks)
nombres: smarttvnoticias.com, smarttvnoticias, Smart TV Noticias
ssh: z4-smarttvnoticias-com-hz473
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 31-dic-2026, 15:13 (medido en el servidor). Primera versión, 15:01.

## Qué es
- Web propia de Z4, WordPress 6.1.1 con PHP 7.4 y z4stack; 109 entradas, la última de may-2017. No urgente. Importante para el SEO (Carlos, 31-dic). El 3-dic se decidió fusionarla con smarttvforos conservando los dominios; «poco probable» desde el 31-dic.
- En marcha: sacarla de ese servidor (estática en Cloudflare Pages, vía libre de Carlos del 31-dic) → `~/work/.claude/tarea-migracion-iosxtreme-smarttvnoticias.md`. **Publicada en pruebas el 2-ene-2027** en https://smarttvnoticias.pages.dev (cuenta de Cloudflare tech.team@); el dominio sigue en el servidor de siempre. En la web real, los scripts minificados dan 404 y Disqus no carga (2-ene).

## Documentos
- [Red de foros y blogs de tecnología](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit).

## Servidor y acceso
- `z4-smarttvnoticias-com-hz473`: VM de Proxmox en hypervisor-001-hz447, 217.182.235.54, SSH 22400, Ubuntu 22.04.
- Lectura: `z4-smarttvnoticias-com-hz473` (certificado hasta el 30-ene-2027). Root: `z4-smarttvnoticias-com-hz473-root`, certificado corto.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups».

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
