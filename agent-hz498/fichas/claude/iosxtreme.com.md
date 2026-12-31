# Ficha: iosxtreme.com
<!-- z4-ficha (lo leen los hooks)
nombres: iosxtreme.com, iosxtreme, iOSXtreme
ssh: z4-iosxtreme-com-hz472
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 31-dic-2026, 15:13 (medido en el servidor). Primera versión, 15:01.

## Ojo, lo primero
- **Cuentas de autor comprometidas** (Jose, AngelVaro, Mario y Ruben) y un enlace de spam en la entrada 7046. Rol quitado el 31-dic, 15:09; falta limpiar. Nada suyo entra en agent-hz498. [Historial](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit#heading=h.r08z3pwp6b76).

## Qué es
- Web propia de Z4, WordPress 6.1.1 con PHP 7.4 y z4stack; 2.642 entradas, la última de sep-2019. No urgente. Importante para el SEO (Carlos, 31-dic). El 3-dic se decidió fusionarla con ipadforos conservando los dominios; «poco probable» desde el 31-dic.
- En marcha: sacarla de ese servidor (propuesto a Carlos el 31-dic: estática en Cloudflare Pages) → `~/work/.claude/tarea-migracion-iosxtreme-smarttvnoticias.md`.

## Documentos
- [Red de foros y blogs de tecnología](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit).

## Servidor y acceso
- `z4-iosxtreme-com-hz472`: VM de Proxmox en hypervisor-001-hz447, 51.255.30.103, SSH 22400, Ubuntu 22.04.
- Lectura: `z4-iosxtreme-com-hz472` (certificado hasta el 30-ene-2027). Root: `z4-iosxtreme-com-hz472-root`, certificado corto.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups». **Hoy no hay ninguna: antes de tocar nada, copia a mano.**

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
