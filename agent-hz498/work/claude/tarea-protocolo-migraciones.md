# Tarea: un protocolo de migraciones que se entienda y se siga
Chat: «Protocolo de migraciones - Diseño», https://claude.ai/code/session_01RiKWLo3kBZa3b7zaSXGwBA, `claude --resume 954dead2-015d-4883-a456-3f3241df2cd1` (abierto el 30-dic-2026, 03:00). Tarea creada el 29-dic desde «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34» (https://claude.ai/code/session_01RiKWLo3Bhc24RzhDEugexb, `claude --resume b7894b34-f45c-54e1-8360-a54d11b91ebf`).
Protocolo actual: [Migraciones web](https://docs.google.com/document/d/1nTrFYUfn0PGmAVBxnqNR_J7pSmQ5MigSsD1-cvWYsRk/edit). Skill: `z4-migracion-web` (SKILL.md y siteground.md). Última lista: [4], contestada; última letra: O.
Formato: leer `~/.claude/output-styles/z4-formato.md` al empezar y tras compactar. Regla nueva (global, D): «Ahorrarle tiempo a Carlos».

## Objetivo
Que quien migre una web (Claude, Aida, Nuria, Maka) encuentre desde el Índice General UN protocolo, sepa qué camino es el suyo y lo siga de principio a fin sin elegir entre notas de distintas épocas.

## Lo que pidió Carlos (29-dic-2026, literal)
«Me parece un poco chapuza lo que estamos haciendo con el protocolo. Los protocolos son sagrados. Siempre debes usar un protocolo y apuntar loq ue haces distinto o incluso crear otro si no es claro. Creao que es el momento de que crees un protocolo que se entienda mejor y está enlazado en el sitio correcto. Crea tarea para hacer esto en paralelo en otro chat, creo que con fable mejor para que tome decisión viendo el bosque.»

## Alcance
- Fase 1, diseño (Fable): leer, mapa, decidir la estructura y proponerla a Carlos. No se escribe nada en Drive.
- Fase 2, escribirlo (Opus), con su OK a la estructura, al título, a la carpeta y al enlace desde el Índice.
- Fase 3, probarlo: que el corte de equipate77 se haga con él.
- Fuera: migrar webs (chat b7894b34); borrar o mover texto de otros sin OK de Carlos.

## Decidido ya por Carlos
- 29-dic: al migrar se copia todo, también `wp-config.php` (solo cambian los datos de la base de datos); fuera, solo cachés, copias y similares. Manda sobre la nota de Maka que lo excluye.
- 27 y 29-dic: entre sitios de SiteGround, el esqueleto de Maka (dominio temporal) con la copia por SSH; UpdraftPlus, de reserva.
- 29-dic: el cuándo de cada copia y de cada corte lo decide él; se le propone una hora con el motivo.

## Hecho
- **30-dic-2026, 03:00-03:13, fase 1 (diseño), sin escribir en Drive ni tocar webs.** Leído, todo viendo las sugerencias (`suggestionsViewMode` = `SUGGESTIONS_INLINE`): Migraciones web (entero), Protocolo de alta (entero), iap-hz512 (entero), y los apartados de migración de z4stack, MySQL, EMAILS, Siteground, Servidores & Cloud, historial de IAP, Ciclo de vida web, WEB & WORDPRESS y Servicios paquetizados; enteros y con el permiso sin comprobar, «Migrar de IONOS a SiteGround» y el de Maka de DigitalOcean a SiteGround. Sin leer: 21 documentos que enlaza Migraciones web (lista en la respuesta [1]); los de z4stack se leen antes de escribir el camino 2.
- **Propuesta entregada a Carlos (lista [1]) y guardada en `~/work/agent-hz498/20261229-protocolo-migraciones/propuesta-fase1.md`:** estructura «a» con tres condiciones, índice, camino 1 (SiteGround a SiteGround) entero y cotejo de los problemas de IAP y equipate77.

## Aprobado por Carlos (respuesta a la lista [1], 30-dic, 03:32; el chat ya está en Opus)
- 1a. Buzones entre SiteGround (Thunderbird con pocos y pequeños; imapsync con muchos o grandes), literal: «OK en general, pero cuando llegue el caso de E77 y muriblat, preguntame antes, porque es posible que no haga falta hacer migracion». Entendido como la migración de los BUZONES (la pregunta era esa); confirmarlo con él al llegar a cada una. **Va como puerta en el protocolo y en F6.**
- 1b. «a»: certificado de origen de Cloudflare instalado antes en el sitio nuevo. 1c. «ok»: `wp db export` en SiteGround, `mysqldump` en z4stack, siempre utf8mb4 y comparando sumas.
- 2. «Ok a con esas condiciones» (estructura a, tres condiciones). 3. «OK» al título «Protocolo de migración de webs».
- 4. Crear y enlazar en los dos puntos del Índice, con el cambio de texto de «Migración de sitio web», literal: «OK. Pero en cada camino enlaza tb los protocolos que ya existen, ya sea como referncia, como protocol actual o como historico. No quiero que se pierda nada.» **Cada camino lleva un bloque «Protocolos que ya existen» con la etiqueta actual / referencia / histórico.**
- 5. «Ok» al aviso en Migraciones web y en tres apartados (sugerencia).
- 6. Maka, literal: «está en otros proyectos de fuera de Z4 y no sabemos cuando podrá volver a ayudarnos, mejor no molestarle excepto en lo que sea absolutamente necesario». No se le pregunta: las tres dudas las aclara el ensayo y van como «sin ensayar». No es revisor.
- 7. «Ok» a recortar la skill tras el corte de equipate77 (antes, solo la línea del enlace, con diff).
- 8. «OK, pero no es preocupante para mi»: retirar las contraseñas a la vista de «Migración a dinahosting» e imapsync, como sugerencia. Lo hace este chat; avisar al b7894b34.
- 9. «OK sí»: guion de copia tras el corte de equipate77, con muriblat de primera prueba.

## Fase 2, hecho (30-dic-2026, 03:36-03:44)
- **Creado: [Protocolo de migración de webs](https://docs.google.com/document/d/1Bo5gOtsx87HFUmUby-6q_NipNL1-WpW4rGPE-AXEZa8/edit)** (Mi unidad de agent-claudina@; carlos.b@ editor, nuria.d@ y aida.s@ comentadoras). Apartados 0-2, camino 1 entero, fichas F1-F10; caminos 3-5 con lo que ya existe y qué cambia; **camino 2 en redacción**. Fuente: `~/work/agent-hz498/20261229-protocolo-migraciones/protocolo.md`.
- **Cambia respecto a la propuesta aprobada (decírselo a Carlos):** el orden 2.1→2.4 perdía las protecciones al poner el wp-config.php copiado; ahora se prepara aparte con ellas y se pone de una vez después de la base de datos (el 2.5 se funde en el 2.4). Nuevo 1.5 (certificado antes) y 4.4/4.5, sin ensayar.
- Como sugerencia y comprobado: dos líneas y un cambio de texto en el Índice General; cuatro avisos en Migraciones web (inicio y tres apartados); contraseñas sustituidas por «CONTRASEÑA» en EMAILS (12, imapsync) y Migraciones web (3, dinahosting). Siguen en el texto hasta que Carlos acepte, y después en el historial de versiones.

## Respuesta de Carlos a la lista [2] (30-dic, ~13:47)
- **Título e índice en todo documento, siempre;** si no estaba en el protocolo de documentación, añadirlo. El índice lo pone él (ya puesto). Los enlaces del protocolo no funcionaban.
- 1. «OK, lo valido. Vamos a probar con E77. Pero al ser el primero piensa bien cada paso.» 2. Ok (acepta él las sugerencias). 3. Ok a la línea de la skill. 4. «Sí hasta que lo valide y lo movamos» (edición directa). 5. Mover los 10 documentos: se pone tarea él, no volver a pedirlo. 6. «No» a la prueba del minuto por Telegram: no proponerla más.
- 7. «A, pero además que sepas que pasar a z4stack hay protocolos hechos por mi y esos se deben respetar, no crear otro nuevo, lo haremos despacio y viendo cada paso. Además hay un nuevo protocolo de mantenimeinto en z4stack que hay que usar tb de referencia porque da ideas actualizadas.»

## Fase 3, hecho (30-dic, 13:48-14:00)
- 57 enlaces internos arreglados (iban a marcadores inexistentes) y comprobados. Revisor nuevo: `~/claude-config/scripts/z4-gdocs-revisa.py`. Para llevar cambios de `protocolo.md` al Doc: `sincroniza.py` (misma carpeta).
- Camino 1 repasado con la ayuda oficial de SiteGround: segundo subdominio para la vuelta atrás (no se puede volver al dominio temporal), hasta 1 h para reutilizar un dominio, volcado antes del 4.3, buzones después del 4.4, correo que envía la web, cachés, monitor e intrusión. Todo entre «[[ No validado Z4:» y «]]»: lo valida Carlos cuando quiera. Avisado el chat b7894b34, que corta hoy.
- Camino 2: ya no es «en redacción»: manda a los protocolos de Carlos, en su orden.
- Entrada en Agentes IA. Inventario al día. Wiki: título e índice, en dos sitios (sugerencia).

## Respuesta de Carlos a la lista [3] (30-dic, ~14:43)
«ok, via libre reglas z4», a «¿Añado la línea a la skill de Google Docs y preparamos el ensayo con dos sitios vacíos antes de mover el dominio de equipate77?». Tres minutos antes, en el chat b7894b34: «1. a [seguir hoy, sin ensayo], pero con esto ya sabrás para muriblat como hacerlo de forma transparente como hicimos con IAP, no? […] Transparente. Eso es loq eu hay que hacer siempre.» Lista [4], contestada a las 15:39: «1. OK a» (sin ensayo de sitios vacíos); **a las 15:49, en b7894b34, decidió cortar SIN puente**: «no quiero sobreingenieria»; se cronometra; «2. hecho pero no es relevante» (el índice: no pedirle más que lo actualice); «3. ya lo haré cuando quiera, olvidate de eso» (validar: **no volver a pedirlo**).

## Siguiente paso exacto
1. **Hecho (30-dic): corte recogido** (17:18) y, a las 18:31, la prueba de apagado (nuevo 5.2; 5.3 y 5.4 corridos), Elementor, buzones, 1.1 y 1.2. 19:16, muriblat (0.3, 2.2, 4.0, F2, F5). Copias: `protocolo-v4` a `v6`.
2. Enlace del registro, puesto en «Usos de este protocolo» (30-dic). b7894b34 pasará si van envío real, panel, compra y ManageWP: cerrar entonces esa línea. Y los tiempos de muriblat (DNS en SiteGround).
3. Tras el corte de muriblat: su `copia.sh`, a claude-config; y recorte de la skill, con diff.
4. Camino 2, tras el corte y antes de Corner Salud y doncopion.es: con Carlos, paso a paso, sobre sus protocolos; leer antes Mantenimiento web en z4stack (bare metal), BASH, Docker, HZ492, DNS y WEB & WORDPRESS.
