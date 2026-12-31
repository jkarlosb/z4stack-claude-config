# Tarea: sacar iosxtreme.com y smarttvnoticias.com de hypervisor-001-hz447
- Chat: aún sin chat propio. Origen: «SSH poscuántico - Aviso de OpenSSH», https://claude.ai/code/session_01RiKWLk8UN33eZs6wWqCyQd, id local `a85452be-bb6e-5afb-bed8-c625bd975d64`.
- Actualizado: 31-dic, 22:16. Protocolo: [migración de webs](https://docs.google.com/document/d/1Bo5gOtsx87HFUmUby-6q_NipNL1-WpW4rGPE-AXEZa8/edit), camino 2, si van a VPS; para estática no hay protocolo (precedente: plan de `pr-diazaparicio-hz441/.claude/pendientes.md`). Skill `z4-migracion-web`.

## Objetivo
Sacar las dos webs del dedicado, para poder darlo de baja.

## Aprobado por Carlos
- 31-dic, ~02:20, literal: «Sí, porque son importantes para el SEO, podemos meterlas en VPS-1 cada una. Lo haces tú todo con un via libre reglas z4 ahora que ya usas bien y te adhieres a los protocolos de Z4 y usas skills.» Siguen siendo suyos: compra, firmas, token de Cloudflare, hora del corte y lo irreversible.
- 31-dic, ~14:58, sobre comprar los VPS-1: «Y si las ponemos estáticas? eso cuesta dinero?». Contestado: 0 €.
- **31-dic, 17:5x: «Sí, via libre reglas Z4 para las dos» (a estáticas, sin VPS-1).** Suyos: token de Cloudflare, firmas, hora del corte.

## Inventario (31-dic, 15:01-15:09, con root, solo lectura)
| | iosxtreme.com (hz472) | smarttvnoticias.com (hz473) |
|---|---|---|
| Entradas publicadas / última | 2.642 / sep-2019 | 109 / may-2017 |
| Categorías y etiquetas con entradas | 32 y 1.226 | 14 y 9 |
| `uploads` | 59.965 ficheros, 3,9 GB, ninguno de más de 25 MB | 477, 53 MB |
| Imágenes propias enlazadas en entradas | 4.053 | 36 |
| Base de datos | 1.036 MB (917 son `simple_history`) | 364 MB (casi todo registros de plugins) |
| Formulario / comentarios | sí, en /contacto / Disqus | no / Disqus |
| Visitas con origen Google (registro) | 434 en 6 días | 1.247 en 29 días |
| Copias en Drive | **de 2023** (ficheros, 2-jun; base de datos, 14-ago; carpeta `10q04W803CpmO08tAMI7DooxuUiQ4CaY6`); las de después fallan. (Dije «ninguna»: error) | bien, base de datos cada 4 h |
- Las dos: Ubuntu 22.04, z4stack, WordPress 6.1.1, PHP 7.4.33, MySQL 8.0.29, 2 vCPU, 2 GB, reinicio pendiente. iosxtreme tiene anuncios de AdSense en el tema. DNS en Cloudflare con NS distintos: mirar en qué cuenta está cada una.
- Límites de Cloudflare (oficial, 31-dic): plan gratis, 20.000 ficheros por web y 25 MiB por fichero, estáticos gratis e ilimitados; de pago, 100.000; R2, 10 GB gratis.

## Incidente en iosxtreme.com: cerrado (31-dic, 17:55-18:04)
Enlace quitado, `wp-login.php` y `xmlrpc.php` en 403 (plantilla y snippet `security` de nginx: sobrevive a un reinicio), phpinfo.php y testtest.php apartados, yago y macconian bloqueados (en smarttvnoticias, macconian). Copias y DESHACER: `/root/z4-copias/20261231-limpieza/`, `/root/z4-baja-*`. Aviso al equipo: General, mensaje 1653, 18:04. Hook: la web es sospechosa, nada suyo entra en agent-hz498 ni en staging.

## Estáticas: dónde estamos (31-dic, 18:05)
- Scripts en cada máquina, `/root/z4-herramientas/` (z4-estatica.sh, z4-estatica-adjuntos.py, z4-copia-local.sh); originales en `~/work/agent-hz498/20261231-estaticas/`. Leen la web en local, sin Cloudflare; resultado en `/srv/z4-estatica/<dominio>`, legible con `agent`.
- **smarttvnoticias.com: lista para publicar en pruebas (31-dic, 18:13).** `limpia.py` quita lo que solo funciona con WordPress (enlace «Acceder», feeds de comentarios y de cada entrada, etiquetas de la cabecera), manda el buscador a Google limitado al dominio y escribe `_headers` y `_redirects`; añadidos `/feed/`, los 5 mapas del sitio y `robots.txt`. Las 212 direcciones de los mapas están; `compara.py` en 4 páginas (portada, entrada, categoría y 404): captura idéntica y mismo texto, menos «Acceder». Sin comprobar hasta publicarla: `_redirects`, `_headers` y Disqus. Copia limpia en el scratchpad de este chat (`stv2/`); se rehace en un minuto desde `/srv/z4-estatica/`.
- **31-dic, 22:16: la generación de iosxtreme está EN BUCLE, no va a terminar sola. No volver a esperarla.** Desde las 21:00 repite 252 direcciones, todas ya pedidas antes, hasta 105 veces cada una; ningún fichero nuevo desde las 18:54. La web no lo nota (carga 0,7, sin errores 5xx). Con root: `systemctl stop z4-estatica`, pedir las 11 que faltan una a una (sin `wget -r`), quitar los nombres con `?` y lanzar el paso de adjuntos. Firma pedida en la lista [8].
- **iosxtreme.com: sin terminar (31-dic, 20:15).** 6.659 ficheros (1.167 son repetidos con `?` en el nombre, que el script quita al acabar), 5.404 páginas, 639 MB, ninguno de más de 25 MiB. Desde las 18:54 no hay páginas nuevas: `wget` repasa enlaces rotos y listados repetidos (`?filter_by=`); 7.205 respuestas 404. **Faltan 11 de las 3.930 direcciones de los mapas:** `/jailbreak/`, `/tag/iwatch/`, `/tag/trucos/`, `/tag/iphone-se/`, `/tag/ipad-pro-9-7/` y `/2014/07/22/ipad-mini-3-mas-fino/` se pidieron y dieron 200, pero no están como carpeta (`jailbreak` quedó guardado como fichero suelto; las demás, por comprobar); las otras 5 no se han pedido. Reparar con root: pasar esos ficheros a `<ruta>/index.html`, pedir lo que falte (también sus páginas 2, 3…) y excluir `filter_by` si se repite.
- Copia completa menos `uploads`, en `/root/z4-copias/20261231-copia-completa/` de cada máquina (con SHA256SUMS). **Falta subirla a Drive en tubería, con `uploads`:** firmas root de las dos y de staging-hz499.
- El monitor de Site24x7 de iosxtreme mira `/2012/02/10/appcity-2012/`: tiene que existir en la estática.

## Siguiente paso
1. Token de Cloudflare solo para smarttvnoticias.com (el de iosxtreme, después: pueden estar en cuentas distintas). Enlace con zone read, dns edit, page edit y cache purge; se guarda en `~/.config/z4/cloudflare-smarttvnoticias`. Publicar en `pages.dev`, comparar y proponer hora de corte.
2. Copia de iosxtreme a Drive, con `uploads`, en tubería: firmas `root-iosxtreme` y `root-staging`. smarttvnoticias ya sube sola (base de datos cada 4 h, ficheros el día 2).
3. iosxtreme, al acabar de generarse: contar ficheros y decidir cómo sale sin pasar por agent-hz498 ni dejar el token en su máquina.
