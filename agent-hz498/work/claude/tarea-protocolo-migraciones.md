# Tarea: un protocolo de migraciones que se entienda y se siga
Chat: «Protocolo de migraciones - Diseño», https://claude.ai/code/session_01RiKWLo3kBZa3b7zaSXGwBA, `claude --resume 954dead2-015d-4883-a456-3f3241df2cd1` (abierto el 30-dic-2026, 03:00; el título no se pudo poner con `set_session_title`: la herramienta no está en este chat). Tarea creada el 29-dic-2026, 21:30, desde «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34» (https://claude.ai/code/session_01RiKWLo3Bhc24RzhDEugexb, `claude --resume b7894b34-f45c-54e1-8360-a54d11b91ebf`).
Protocolo actual: [Migraciones web](https://docs.google.com/document/d/1nTrFYUfn0PGmAVBxnqNR_J7pSmQ5MigSsD1-cvWYsRk/edit). Skill: `z4-migracion-web` (SKILL.md y siteground.md). Último «Qué necesito de ti»: [1] (30-dic-2026, 03:1x), sin contestar.
Formato: leer `~/.claude/output-styles/z4-formato.md` al empezar y tras compactar.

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
- Copias temporales de los documentos (llevaban contraseñas), borradas con `shred` a las 03:13.

## Espera a Carlos (lista [1], 30-dic)
1. OK a la estructura. 2. Título. 3. Dónde se crea y desde qué dos puntos del Índice se enlaza. 4. Aviso en Migraciones web y en tres apartados. 5. Tres fallos de contradicciones (correo entre SiteGround, certificado con la nube puesta, `wp db export`). 6. Quién pregunta a Maka y si revisa. 7. Skill: se recorta después del corte de equipate77. 8. Contraseñas a la vista antes de enlazar esos apartados. 9. Guion de copia tras el corte de equipate77 (propuesta). 10. Cambiar el chat a Opus al aprobar.

## Siguiente paso exacto
Con el OK de Carlos a [1] y el chat ya en Opus: crear el documento (skill `z4-google-docs`), escribir primero los apartados 0 a 2 y el camino 1, enlazarlo, y pasarlo al chat b7894b34 para el corte de equipate77. Sin su OK no se crea ni se enlaza nada.
**Último paso de la fase 2, en el mismo paso que el enlace del Índice General:** actualizar la hoja Inventario de protocolos y skills (pestaña «Índice», su fila con tipo, skill y enlace; «Apartados», sus títulos; «Léeme», recuentos y fecha). Lo pide Carlos el 30-dic, 03:15, en el chat b7894b34, según lo apuntado por ese chat en `pendientes-protocolo-de-migraciones.md`: «cuando crees el nuevo protocolo actualiza ese sheet». La tarea no se cierra sin esto.
