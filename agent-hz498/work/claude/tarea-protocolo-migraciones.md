# Tarea: un protocolo de migraciones que se entienda y se siga
Chat: por abrir (título: «Protocolo de migraciones - Diseño»). **Al abrirlo, poner aquí el enlace y el id local.** Tarea creada el 29-dic-2026, 21:30, desde «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34» (https://claude.ai/code/session_01RiKWLo3Bhc24RzhDEugexb, `claude --resume b7894b34-f45c-54e1-8360-a54d11b91ebf`).
Protocolo actual: [Migraciones web](https://docs.google.com/document/d/1nTrFYUfn0PGmAVBxnqNR_J7pSmQ5MigSsD1-cvWYsRk/edit). Skill: `z4-migracion-web` (SKILL.md y siteground.md). Último «Qué necesito de ti»: ninguno.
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

## Siguiente paso exacto
Abrir el chat con el primer mensaje que está en `pendientes-protocolo-de-migraciones.md` y empezar la fase 1.
