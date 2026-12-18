# CLAUDE.md — z4studios-com-hz455 (PRODUCCIÓN, web de Z4 Studios)

> **Tercer servidor más importante de Z4, después del de PR (hz492) y el de IAP** (Carlos, 7-dic-2026). Tratarlo como producción crítica.
> Claude trabaja desde agent-hz498. Las rutas son de hz455. Leer: `ssh z4studios-com-hz455` (agent, sin sudo ni docker). Contenido de WordPress: `agent-web` (alta el 10-dic-2026, principal `web-z4studios`, contenedor `web`; `sudo -n z4-wp …` y `z4-wp-copia`; alias `z4studios-com-hz455-web` en el `~/.ssh/config` de hz498 y certificado en `~/.ssh/z4-z4studios-com-hz455-web-cert.pub`, que Carlos firma por tarea con `z4-firma web-z4studios +45m ~/.ssh/z4-ca-mac/llaves/z4-z4studios-com-hz455.pub "<tarea>"`: la llave es la misma que la de root, **no existe `…-hz455-web.pub`** (18-dic-2026, se la di mal); usado el 17 y el 18-dic-2026). Sistema: `agent-root` (principal `root-z4studios`). Root por docker como akuario, solo como excepción. Lo largo (un `find /` tarda unos 6 min) se lanza con `sudo systemd-run` en el servidor, no colgado de la conexión.

## Qué es
Droplet de DigitalOcean `z4studios-com-hz455`, 207.154.227.223, Ubuntu 22.04, SSH 22400. **z4studios.com** (WordPress con z4stack: contenedores `web`, `db`, `server`, `certs`, `cron`). Firewall de DigitalOcean con la etiqueta `clients`: el 22400 está abierto a todos. Datos generales: [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0).

## Documentos
- Ficha e historial: [WEB - Z4 STUDIOS](https://docs.google.com/document/d/1_qWvjwbbAtdW3PzLUEmNSz7Z9YyG-mxzaHgrqzzg5Wo/edit?tab=t.0#heading=h.dn2yhbz619dn). Antes de tocar nada: su apartado [«¡Antes de actualizar o gestionar!»](https://docs.google.com/document/d/1_qWvjwbbAtdW3PzLUEmNSz7Z9YyG-mxzaHgrqzzg5Wo/edit?tab=t.0#heading=h.yzwk3sqcqbwc). Al final, «Protocolo crear una landing de servicio» (Nuria y Aida).
- [Sysadmin (server, host) - Z4 STUDIOS](https://docs.google.com/document/d/1Vqnx6rYYz3pYUHXPTNcvDStk4iK35OlV-d-QlMhRgbg/edit?tab=t.0): servidor, WP Rocket con Rocket-Nginx, cron, despliegue.
- [SEO - Z4 STUDIOS](https://docs.google.com/document/d/1DFmt9r76ukNJ1jCvoKtMxl_ANtZjVLtmwZVFjEPt1Lg/edit?tab=t.0): protocolo SEO, plan de contenidos con KW por servicio (20-ene-2026), Semrush, datos estructurados.
- [Protocolo y ejemplos reales para crear una Landing de Servicio (v2.2)](https://docs.google.com/document/d/1EcoZfSNP58NEGaaw0iOWtcEk3gCLUYGITYYZ1zmldbE/edit?tab=t.0): estructura, opciones a generar y ejemplos reales de cada landing.
- [Documentación interna - Proyecto Z4](https://docs.google.com/document/d/1A-Np1akjACPA6vIFTJoDBzDkJKTp4F9HvIZf0EvIqy8/edit?tab=t.0#heading=h.po5p5eclsbhm): empresa, servicios, landings, Kit Digital/Consulting, planes y tarifas.
- Cómo están hechas las landings y lo comprobado del servidor: `.claude/hechos.md`.

## Reglas
- Producción crítica: nada que cambie sin OK de Carlos; pruebas de menor a mayor riesgo y comprobar la web (Cloudflare delante) después de cada cambio.
- **Hackeado el 2-dic-2026 y restaurado desde la copia de DO del 25-nov.** Las pruebas (snapshot «HACKEADA-…» de DO, tar en foros-hz470 y en Drive; ver `.claude/hechos.md`) no se tocan ni se borran.
- Su z4stack va en otra rama que el de PR: no copiar cambios de PR sin revisar antes la diferencia.
- En `/z4/web`, no hacer commits como root (deja ficheros de `.git` como `root:root` y rompe el git de akuario); si no queda otra, `chown` después.

## Estado
Pendientes (incluido lo que queda del incidente del 2-dic) en `.claude/pendientes.md`. Certificados del 6-dic: `../foros-hz470/.claude/hechos.md`.
