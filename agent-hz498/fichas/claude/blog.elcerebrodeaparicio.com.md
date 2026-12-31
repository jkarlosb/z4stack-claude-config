# Ficha: blog.elcerebrodeaparicio.com (blog El Cerebro de Aparicio)
<!-- z4-ficha (lo leen los hooks)
nombres: blog.elcerebrodeaparicio.com, blog el cerebro, blog del cerebro, blogcerebro
ssh: pr-blogelcerebrodeaparicio-hz438
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 31-dic-2026, 01:29 (solo con documentación: tarea `20261219-1258-caida-blog-el-cerebro-de-aparicio`, pendientes y Z4 Servers). Primera versión.

## Qué es
- Blog en Joomla (PHP 5.6 y MySQL 5.6), de E-Contenidos (Pedro Aparicio: lo que pida es prioritario). No es VIP.
- **No confundir** con la web de WordPress de El Cerebro de Aparicio, que está en SiteGround (`pr-elcerebrodeaparicio-hz449`).
- Decidido por Carlos (20-dic): pasar lo importante al WordPress y después eliminar el blog y su servidor. Sin urgencia.

## Documentos
- Historial, en [EC parte 1](https://docs.google.com/document/d/1xqxar3G_7XuGCvobxpn5U7JBUu7KJaZaT4PVoxu3uDk/edit) (el conector no la abre por tamaño). El servidor no tiene documento propio, y no hace falta (Carlos, 20-dic).
- Mis notas: `~/work/.claude/pendientes-blog-el-cerebro-de-aparicio.md`.

## Servidor y acceso
- `pr-blogelcerebrodeaparicio-hz438`: droplet de DigitalOcean, 165.22.24.124, SSH 22400, Ubuntu 20.04 (por la versión de SSH, 14-dic), 2 GB de RAM y 1 GB de swap (20-dic), z4stack antiguo.
- Lectura: `pr-blogelcerebrodeaparicio-hz438` (certificado hasta el 30-ene-2027). Root: `-root`, certificado corto `root-blogcerebro`.
- Disco al 88 % (20-dic).

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups». Sin comprobar por dentro.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
- Apache limitado a 20 procesos y `memory_limit` de 256M a propósito, por las caídas por falta de memoria (20-dic).

## Últimos cambios
- 20-dic: 14 horas de caída por memoria; límite de Apache, swap y baja de yago, macconian y blumer.
