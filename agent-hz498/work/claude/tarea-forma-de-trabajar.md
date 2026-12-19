# Tarea: nueva forma de trabajar (un chat por tarea, compactar en vez de relevo, cerebro ordenado)

Chat: «Forma de trabajar - relevos, formato y autonomía · 5f08a294», https://claude.ai/code/session_01RiKWLjNyU7mPHgVJt32eTh (`claude --resume 5f08a294-ec14-5688-a427-abd31a69fa05`). Actualizado: 19-dic-2026, 17:04. Es el fichero de tarea del piloto: se relee entero después de cada compactación.

## Objetivo
Que Carlos trabaje con un chat por tarea, sin perder el objetivo ni información, con menos preguntas de organización y con un cerebro (CLAUDE.md, skills, pendientes) más corto y sin contradicciones.

## Alcance
- Dentro: reglas de formato y de autonomía; ficheros de tarea y hook que los vuelve a meter tras compactar; texto y umbral del aviso de contexto; sacar el Estado del CLAUDE.md de work; partir `pendientes.md` por frentes; cerrar los chats abiertos sin perder nada; armonizar las reglas que quedaron sustituidas; estructura de los CLAUDE.md y de las carpetas (decide Carlos).
- Fuera: el trabajo de fondo de cada chat que se cierra (sigue en pendientes) y la limpieza grande del global (29-dic).

## Aprobado por Carlos (19-dic-2026)
- Respuestas por bloques y cierre como índice (global, J).
- En organización, GitHub y documentación: hacer y contarlo, sin pedir OK. Nunca perder información ni historial ni pisar lo de otros; OK antes de eliminar (global, D).
- OK al piloto «una tarea = un chat = un fichero de tarea».
- Relevo solo al cambiar de tarea, o si el chat se ha torcido. Sin tope por número de compactaciones («¿por qué querría hacer relevo, excepto cuando cambiemos de tarea?»).
- Cerrar ya todos los chats abiertos, bien hecho: subir sus cambios y no perder sus preguntas.
- Contradicción entre instrucciones: preguntar y arreglar, no elegir (global, C).
- Hacerlo bien va antes que hacerlo rápido (global, D).

## Hecho
- 15:20: reglas J y D en el global (d52c41f); analítica y cifras base en `claude-config/agent-hz498/20261219-analitica-sesiones/` (e1f0743).
- 17:0x: subido a GitHub todo lo que los chats abiertos tenían sin subir, 25 cambios y 3 commits (af8b51b; `sync.sh` dijo «No queda nada sin subir»).
- 17:04: reglas C (contradicciones) y D (bien antes que rápido) en el global; este fichero.

## Datos medidos que deciden
- Compactar cuesta unos 0,9 $ y un relevo 2,6 $ de mediana. Retomar un chat parado más de 1 h, 1,06 $.
- Compactación automática en los chats de Opus: en pleno trabajo salta a unos 245k (25 medidas, 217-265k; antes del 15-dic, 307-406k). No se ha encontrado quién fija ese umbral: no hay nada en los ajustes ni en el entorno. En reposo salta a los 54-55 min de parar (22 medidas). Las `tg-*` compactan a 275k y la centralita a 150k (variable en `z4-tarea` y `z4-centralita`). En Fable 5.2 este chat pasó de 470k sin compactar.
- Entre dos compactaciones caben unas 50 llamadas, 5 mensajes de Carlos y 1,9 h. Cada mensaje de Carlos añade unos 22k tokens.
- `z4-aviso-contexto` no limita nada, solo avisa. El instalado tiene el umbral en 200k (el de 275k está en el repo, sin instalar) y su texto recomienda relevo.

## Chats sin archivar el 19-dic (11) y lo que dejan vivo
Todos tienen su estado en pendientes y nada sin subir: se pueden archivar.
1. «Autorizar Claude por Telegram con seguridad · a85a7635»: instalar el hook de encargos duplicados (orden con sudo, en ese chat y en pendientes) y la lista de 7 decisiones de la «revisión A» (pendientes → «Autorizar a Claude por Telegram con seguridad» → «19-dic, 04:03-04:19»). La primera: dar por hecho el bloqueo de nginx en `master` de z4stack (0c30abb) y apuntar aparte la unión de ramas (recomendado).
2. «ID de chat en título de sesiones · 15f2ddc9»: nada. El id en el título funciona (este chat lo lleva).
3. «Limpieza y rotación de copias en Drive» (eba9f5e8): URGENTE, purgar en Cloudflare la copia de la BD de somoslievre; aceptar las sugerencias del Historial web de Equipate77.
4. «Z4 Servers propuesta de nombres» (3200e085): documentar `z4-hook-horas` (Agentes IA, entrada del 19-dic, y línea en el historial de agent-hz498). Tarea de Claude, con OK ya dado.
5. «Niveles de acceso y diagnóstico Claude» (88b68170): alta de `agent-diag` en PR con Carlos delante (paso B).
6. «Script z4 aviso contexto · 86f36f30»: nada (hook del título instalado, commit subido).
7. «diazaparicio estático - Fase 0» (99427924): Carlos crea el droplet y pasa la IP; certificado root corto de staging-hz499 cuando se pida.
8. «Alertas seguridad Solid y parches» (971cf3cd): regla de tech@ en la consola de Google (qué casillas tiene en «Messages to affect») y un correo de prueba desde fuera.
9. «Sesión tg-anka-baja-hosting colgada» (3ca24a92): nada.
10. «Migración de IAP a iap-hz512» (5135d32f): pedía terminar la instalación del aviso a 275k; la sustituye la instalación nueva del piloto. A.4 y A.5 de IAP siguen en pendientes.
11. «necesito una lista de pendientes organizada…» (9bed7f2c): nada.

Cómo se cotejó: última petición de cada chat (leída de su transcript) frente a pendientes. No vistos: los chats anteriores al 9-dic en la lista de la app; los 12 procesos vivos cuadran con estos 11 más este.

## Siguiente paso exacto
1. Carlos archiva los 11 chats y compacta este.
2. Paquete de instalación único (root; lo instala Carlos con la copia congelada): hook `SessionStart` con origen `compact` que imprime el fichero de tarea del chat, y `z4-aviso-contexto` con texto nuevo (compactar, no relevo) y umbral revisado. Se prueba compactando un chat de prueba.
3. Con los chats cerrados: el Estado del CLAUDE.md de work pasa a `.claude/estado.md` y `pendientes.md` se parte en un fichero por frente (mover sin borrar, cuadrando recuentos; adaptar `sync.sh`).
4. Armonizar el texto de las reglas sustituidas (L, N, O, P, skills `z4-relevo` y `z4-apuntar-regla`, «Respaldo» de work) y reescribir la skill `z4-relevo` para el modo nuevo.
5. Volver a medir a las dos semanas con los scripts de analítica.

## Esperando a Carlos
- Estructura del cerebro: A (dos niveles limpios, recomendada), B (un solo CLAUDE.md) o C (partir el global en reglas por tema).
- Filosofía: ¿se añade que «MVP recorta el alcance, no la calidad ni las comprobaciones»?
- Archivar los 11 chats y `/compact` en este.
- Opcional: `/autocompact` sin valor en un chat de Opus, para saber quién fija el umbral de unos 245k.

## Aparcado
- Subir o bajar el umbral de compactación: se decide con datos tras el piloto.
- `/doctor prompt-audit` (auditoría oficial de instrucciones contradictorias): después de armonizar.
