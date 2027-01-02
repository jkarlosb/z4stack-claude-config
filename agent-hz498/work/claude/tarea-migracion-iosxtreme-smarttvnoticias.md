# Tarea: sacar iosxtreme.com y smarttvnoticias.com de hypervisor-001-hz447
- Chat: «smarttvnoticias e iosxtreme - Pasar a estáticas · 0512566c», https://claude.ai/code/session_01RiKWLkB4P8VovXKELtPWrr, `claude --resume 0512566c-d4fd-421e-8a51-ccc059456d35`. Viene del chat «SSH poscuántico · a85452be» (https://claude.ai/code/session_01RiKWLk8UN33eZs6wWqCyQd).
- Actualizado: 2-ene-2027, 21:21. Última lista y letra de este chat: [1] y D. Protocolo: [migración de webs](https://docs.google.com/document/d/1Bo5gOtsx87HFUmUby-6q_NipNL1-WpW4rGPE-AXEZa8/edit), camino 2, si van a VPS; para estática no hay protocolo (precedente: plan de `pr-diazaparicio-hz441/.claude/pendientes.md`). Skill `z4-migracion-web`.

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
- **smarttvnoticias.com: lista para publicar en pruebas (31-dic, 18:13).** `limpia.py` quita lo que solo funciona con WordPress (enlace «Acceder», feeds de comentarios y de cada entrada, etiquetas de la cabecera), manda el buscador a Google limitado al dominio y escribe `_headers` y `_redirects`; añadidos `/feed/`, los 5 mapas del sitio y `robots.txt`. Las 212 direcciones de los mapas están; `compara.py` en 4 páginas (portada, entrada, categoría y 404): captura idéntica y mismo texto, menos «Acceder». Sin comprobar hasta publicarla: `_redirects`, `_headers` y Disqus.
- **iosxtreme.com: completa y limpia, lista para publicar en pruebas (1-ene-2027, 21:10).** En `/srv/z4-estatica/limpia-iosxtreme.com`; la hace `/root/z4-herramientas/limpia-iosxtreme.py /z4/web/httpdocs/wp-content/uploads` (original en `20261231-estaticas/`). **18.736 ficheros** (tope gratis, 20.000), 1,9 GB, el mayor de 10,9 MiB; las 3.930 direcciones de los mapas están. Fuera 2.545 miniaturas de hasta 150 px; recuperadas 432 imágenes con acentos; 146 fotos que `wget` guardó como página, ahora redirección (en smarttvnoticias no pasa). La copia sin limpiar, en `/srv/z4-estatica/iosxtreme.com`.
  - Capturas: se comparan una vez publicada (nada suyo entra en agent-hz498).
  - Formulario de /contacto: escribe a info@iosxtreme.com y su servidor de correo (51.255.95.127) no responde: hoy casi seguro que no llega. Quitado en la copia estática y enlazado al contacto de Z4 Studios (Carlos, 2-ene: «OK, a»); la anterior, en `limpia-iosxtreme.com.antes-20270102`. Los tres correos @iosxtreme.com de esa página, fuera (Carlos, 2-ene, 20:45: «Ok»), con su título y el párrafo que remite a ellos: ya en el guion de aquí, probado en su máquina sin escribir; también el botón de correo de Javier de 2.404 cajas de autor (Carlos, 2-ene, lista [12]: «Ok»; probado en las 5.434 páginas: quedan 0); falta copiarlo allí y regenerar, con la misma firma root de la publicación.
- Copia completa menos `uploads`, en `/root/z4-copias/20261231-copia-completa/` de cada máquina (con SHA256SUMS). **iosxtreme: completa, con `uploads`, en Drive desde el 2-ene, comprobada.**
- El monitor de Site24x7 de iosxtreme mira `/2012/02/10/appcity-2012/`: tiene que existir en la estática.

## Siguiente paso
1. **smarttvnoticias.com, publicada en pruebas (2-ene, 21:02): https://smarttvnoticias.pages.dev.** Token comprobado (una sola web, caduca el 9-ene), cuenta de tech.team@ `62f387962463a8a89224bbda7264b420`, zona `56c70b7b47ceea9a7f2a50ed79162b9c`. Proyectos `smarttvnoticias` y `smarttvnoticias-raiz` (301 de sin www a www). 870 ficheros iguales en 3 vueltas (`completa-smarttvnoticias.py` añade 391 imágenes sin enlazar y quita el calendario). Se publica con `~/.local/share/z4-wrangler/caja.sh <carpeta> wrangler pages deploy /web --project-name …` (bwrap: no ve /home; token por variable de entorno). Carpetas publicadas: `~/work/agent-hz498/20270102-stn-cloudflare/publicado/{stv3,raiz}`; guiones, en `~/work/agent-hz498/20261231-estaticas/`. Token: `~/.config/z4/cloudflare-smarttvnoticias` (Carlos lo creó para esta web; nunca en la línea de órdenes). Ya roto en la web real: scripts minificados en 404 y Disqus sin cargar.
   - **Corte. Falta que Carlos diga cuándo: le recomendé «en cuanto firmes» y pegó la firma (2-ene, ~21:10) sin decir «a»; confirmarlo en una línea antes de tocar el DNS.** a) HECHO (2-ene, 21:11; firma leída, sin cambiar nada): 202 días de registros (`urls-202-dias.tsv`, sin IP; `prueba_urls.py`). Las entradas, categorías, etiquetas e imágenes visitadas responden; lo que falla es de WordPress o de escáneres, salvo `…/comment-page-1/`, `…/embed/` y `/feed/atom/`. **HECHO (21:20):** redirecciones publicadas y probadas (867/870 iguales; las 3 restantes, comment-page-1 que ahora redirigen a propósito); las genera `completa-smarttvnoticias.py`. **`?z4test` = monitor de Site24x7** (como cornersalud.com/?z4test); en pruebas da 200: el corte no lo rompe. **iosxtreme: mismas reglas en `limpia-iosxtreme.py` antes de publicar**; b) añadir `www.` al proyecto y la raíz a `-raiz` (API `POST …/pages/projects/<p>/domains`); c) cambiar los dos registros A (217.182.235.54, nube) por CNAME a `<p>.pages.dev`; no tocar mail, smtp, webmail, ftp, MX ni SPF; d) vaciar caché; e) comprobar: 870 ficheros en www, **sin `X-Robots-Tag: noindex`**, http→https, raíz→www, robots y mapa, monitor. **Vuelta atrás:** volver a poner los dos A (`~/work/agent-hz498/20270102-stn-cloudflare/dns-antes-2056.json`, 600); la máquina sigue encendida unas semanas.
   - Documentado en Drive (sugerencia): [Red de foros y blogs, entrada de smarttvnoticias.com](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit#heading=h.dxq4v79kw7dg); añadido de las 21:20 (redirecciones, `?z4test`, «Resuelto» del repaso de registros). Falta escribir el protocolo «web a estática».
   - Después: borrar el token y avisar a Carlos para que lo revoque; `servidores.txt` del vigía, Z4 Servers y ficha.
2. Copia de iosxtreme a Drive: hecha (2-ene). smarttvnoticias ya sube sola (base de datos cada 4 h, ficheros el día 2).
3. iosxtreme: publicar (el enlace a z4studios.com/contacto responde bien, 2-ene 20:46; sin envío de prueba, Carlos). Cómo sale sin pasar por agent-hz498: `wrangler` en su propia máquina, con un token de horas, pasado por la conexión y sin escribirlo en su disco.

## Reglas nuevas (2-ene-2027, aviso del chat «Zerebro autónomo · a182c952»)
- Global, sección A, «Consigliere crítico»: ante una idea, plan o decisión de Carlos, antes de ejecutarla, decirle lo débil con dato o argumento y qué haría yo; sin inventar críticas; decide él.
- Skill `z4-google-docs`, «Cómo documentar»: una idea o proceso nuevo son cuatro piezas enlazadas en los dos sentidos (H1 en el documento del tema, protocolo, historial e Índice General). Aplica al protocolo de «web a estática» cuando se escriba.
