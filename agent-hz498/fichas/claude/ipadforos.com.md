# Ficha: ipadforos.com
<!-- z4-ficha (lo leen los hooks)
nombres: ipadforos.com, ipadforos, ipad foros
ssh: foros-hz470
-->
Cómo está la web HOY. El historial vive en Drive y aquí solo se enlaza. Lo que ya dice Z4 Servers (copias, mantenimientos, licencias) no se repite aquí: se enlaza, y solo se añade lo que hace falta para tocarlo. Cada dato lleva la fecha en que se comprobó. Sin contraseñas ni tokens.

**Revisada:** 31-dic-2026, 02:48 (solo con documentación: `foros-hz470/.claude/hechos.md`, Red de foros y Z4 Servers). Primera versión.

## Qué es
- Foro propio de Z4, fundado por Carlos el 28-ene-2010. phpBB 3.0.12 con cambios propios («COOKCODE»), 421k mensajes (3-dic). Prioridad 300 en Z4 Servers, sin mantenimiento. Los foros no son prioridad (Carlos, 29-dic).
- El 31-dic y el 1-ene se dieron de baja 11 cuentas que lo pidieron (en foroipod.com, otras 2). Protocolo: [Dar de baja a un usuario de un foro](https://docs.google.com/document/d/18UcDcflPppckK3L-5r90rzs3UEt-udr9o9lhGxhscKE/edit).
- Registro cerrado y spam ocultado el 3-dic. Migrarlo a WordPress + wpForo es poco probable: no es rentable (Carlos, 31-dic).

## Documentos
- [Red de foros y blogs de tecnología](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit): historial y ficha. Instrucciones y hechos: `~/work/foros-hz470/CLAUDE.md` y `~/work/foros-hz470/.claude/hechos.md`.

## Servidor y acceso
- `foros-hz470` (producción, comparte servidor con otros 7 foros), carpeta `/home/docker/ipadforos.com`, contenedores `ipadforos-web-1` e `ipadforos-mysql-1`, base de datos `ipadforos_DB` (MariaDB 5.5, MyISAM, 4,2 GB). Cloudflare delante; el origen solo admite Cloudflare.
- Lectura: `foros-hz470` (sin sudo ni docker, no llega a la base de datos). Estándar: `foros-hz470-web`, certificado `web-foros`, solo para bajas de usuarios (31-dic; skill `z4-baja-usuario-foro`). Root: `foros-hz470-root`, certificado corto `root-foros`.

## Copias
- Cómo y cada cuánto: [Z4 Servers → Webs](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit), columna «Backups». **No hay ninguna automática: antes de tocar la base de datos, copia a mano.** Completa y cifrada del 2-ene-2027 en [Drive](https://drive.google.com/drive/folders/1dY3rVqCNTZh4LGHSc-arksD9ak1P-TOW) (los 8 foros); una al año.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos. `config.php` y los compose llevan contraseñas: no mostrarlos.
