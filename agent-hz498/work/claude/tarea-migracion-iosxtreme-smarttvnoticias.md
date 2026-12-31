# Tarea: sacar iosxtreme.com y smarttvnoticias.com de hypervisor-001-hz447
- Chat: aún sin chat propio. Origen: «SSH poscuántico - Aviso de OpenSSH», https://claude.ai/code/session_01RiKWLk8UN33eZs6wWqCyQd, id local `a85452be-bb6e-5afb-bed8-c625bd975d64`.
- Actualizado: 31-dic, 15:13. Protocolo: [migración de webs](https://docs.google.com/document/d/1Bo5gOtsx87HFUmUby-6q_NipNL1-WpW4rGPE-AXEZa8/edit), camino 2, si van a VPS; para estática no hay protocolo (precedente: plan de `pr-diazaparicio-hz441/.claude/pendientes.md`). Skill `z4-migracion-web`.

## Objetivo
Sacar las dos webs del dedicado, para poder darlo de baja.

## Aprobado por Carlos
- 31-dic, ~02:20, literal: «Sí, porque son importantes para el SEO, podemos meterlas en VPS-1 cada una. Lo haces tú todo con un via libre reglas z4 ahora que ya usas bien y te adhieres a los protocolos de Z4 y usas skills.» Siguen siendo suyos: compra, firmas, token de Cloudflare, hora del corte y lo irreversible.
- 31-dic, ~14:58, sobre comprar los VPS-1: «Y si las ponemos estáticas? eso cuesta dinero?». **Contestado: 0 € en Cloudflare Pages; recomendado. Espera su OK (lista [6]). No comprar los VPS-1 hasta entonces.**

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
| Copias en Drive | **ninguna: la unidad 0AEzsg1B7B1EuUk9PVA ya no existe** | bien, base de datos cada 4 h |
- Las dos: Ubuntu 22.04, z4stack, WordPress 6.1.1, PHP 7.4.33, MySQL 8.0.29, 2 vCPU, 2 GB, reinicio pendiente. iosxtreme tiene anuncios de AdSense en el tema. DNS en Cloudflare con NS distintos: mirar en qué cuenta está cada una.
- Límites de Cloudflare (oficial, 31-dic): plan gratis, 20.000 ficheros por web y 25 MiB por fichero, estáticos gratis e ilimitados; de pago, 100.000; R2, 10 GB gratis.

## Incidente en iosxtreme.com (31-dic)
Cuatro cuentas de autor adivinadas (Jose, AngelVaro, Mario, Ruben) y un enlace a autolife.news en la entrada 7046. Rol quitado a las 15:09; copia y DESHACER en `/root/z4-copias/20261231-incidente-autores/`. [Entrada](https://docs.google.com/document/d/1uo1ZHLdv-rKdJSwC4iSSr00uArIJipLSxftchEAuT1g/edit#heading=h.r08z3pwp6b76). Pendiente de OK: quitar el enlace, cerrar wp-login.php y xmlrpc.php, apartar phpinfo.php y testtest.php, y bloquear yago y macconian. Aviso al equipo por Telegram: sin enviar. La web es sospechosa: nada suyo entra en agent-hz498 ni en otro servidor nuestro; la estática se genera en su propia máquina.

## Siguiente paso
Con su OK a estáticas: smarttvnoticias.com primero (piloto), copia completa de cada WordPress a Drive antes de nada (iosxtreme no tiene), plan con tabla «Fuera del protocolo» y chat propio (`z4-abre-chat.sh`).
