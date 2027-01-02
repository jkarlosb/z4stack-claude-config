# Ficha: iosxtreme.com
<!-- z4-ficha (lo leen los hooks)
nombres: iosxtreme.com, iosxtreme, iOSXtreme
ssh: z4-iosxtreme-com-hz472
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 2-ene-2027, 17:09 (medido en el servidor). Primera versión, 15:01.

## Ojo, lo primero
- **Cuentas de autor comprometidas** (Jose, AngelVaro, Mario y Ruben) y un enlace de spam en la entrada 7046. Limpiada el 31-dic, 17:55: sin rol, sin enlace, y **panel y XML-RPC cerrados (403)**; para entrar al panel hay que reabrirlo (`/root/z4-copias/20261231-limpieza/DESHACER.txt`). Nada suyo entra en agent-hz498. [Historial](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit#heading=h.r08z3pwp6b76).

## Qué es
- Web propia de Z4, WordPress 6.1.1 con PHP 7.4 y z4stack; 2.642 entradas, la última de sep-2019. No urgente. Importante para el SEO (Carlos, 31-dic). El 3-dic se decidió fusionarla con ipadforos conservando los dominios; «poco probable» desde el 31-dic.
- En marcha: sacarla de ese servidor (estática en Cloudflare Pages, vía libre de Carlos del 31-dic). **Copia estática lista (1-ene-2027), sin publicar**, en `/srv/z4-estatica/limpia-iosxtreme.com`; la web no usa nada de ahí ([historial](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit#heading=h.t03nammhdb02)) → `~/work/.claude/tarea-migracion-iosxtreme-smarttvnoticias.md`.
- Formulario en /contacto: escribe a info@iosxtreme.com; el servidor de correo del dominio (51.255.95.127) no responde en el puerto 25 (1-ene-2027), así que casi seguro que no llega. En la versión estática se quita y se enlaza al contacto de z4studios.com, y se quitan los tres correos de esa página (Carlos, 2-ene-2027; lo segundo, en el guion y sin aplicar aún); la web real sigue igual. También se quita el botón a javier@iosxtreme.com de 2.404 cajas de autor (Carlos, 2-ene; en el guion, sin aplicar aún).

## Documentos
- [Red de foros y blogs de tecnología](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit).

## Servidor y acceso
- `z4-iosxtreme-com-hz472`: VM de Proxmox en hypervisor-001-hz447, 51.255.30.103, SSH 22400, Ubuntu 22.04.
- Lectura: `z4-iosxtreme-com-hz472` (certificado hasta el 30-ene-2027). Root: `z4-iosxtreme-com-hz472-root`, certificado corto.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups». **Automáticas, ninguna desde ago-2023** (la unidad a la que apuntan ya no existe). En Drive, [ficheros del 2-jun-2023 y base de datos del 14-ago-2023](https://drive.google.com/drive/folders/10q04W803CpmO08tAMI7DooxuUiQ4CaY6). **Completa y cifrada del 2-ene-2027**, en la misma carpeta, subcarpeta `20270102-1650-antes-de-estatica` (base de datos, ficheros, `uploads` y configuración; bajada y abierta entera; se abre como dice la cabecera de `z4-copia-cifrada.sh`).

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
