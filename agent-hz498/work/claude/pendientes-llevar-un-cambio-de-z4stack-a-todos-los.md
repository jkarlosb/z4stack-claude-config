## Llevar un cambio de z4stack a todos los servidores: lista de versiones y script (OK de Carlos, 22-dic-2026, 18:20)
Sesión de origen: chat «doncopion compra y bot - que un cliente compre bien y qué solución aplicar», https://claude.ai/code/session_01RiKWLmvjiaTJQyVemeR5eu, `claude --resume 9b42a8b9-8c46-571a-a36d-6d8d7086dd0d`.
- **Problema:** un cambio en z4stack hay que repetirlo servidor a servidor. Por eso el equipo dejó de usarlo para muchas webs en 2023 y pasó a SiteGround (Carlos, 22-dic). Hoy sigue pasando: el fallo de nginx 1.21.6 se vio del 18 al 20-nov, Carlos decidió el 15-dic subir a 1.30.9 y el 22-dic sigue en prioridades como pendiente en z4studios.com (no comprobado ese día en el servidor).
- **Objetivo:** que un cambio probado en staging llegue a todos los servidores con z4stack sin rehacer el trabajo en cada uno, para poder pasar más webs a z4stack.
- **Orden (Carlos, OK del 22-dic):** antes de migrar doncopion.es y Corner Salud. Sin fecha.
- **Tipo: estructural** (de ese script dependerían todos los servidores). Solo está aprobada la tarea: el diseño se enseña a Carlos antes de hacer nada.
- **Idea de partida, sin diseñar:** (1) lista de qué versión del stack y de cada pieza tiene cada servidor, en solo lectura; (2) script que aplique el cambio de uno en uno, staging primero, con comprobación de la web y vuelta atrás; para si uno falla. Estrenarlo con la subida de nginx a 1.30.9 (bloque «nginx 1.21.6 con HTTP/2»).
- **A tener en cuenta:** Carlos firma el root de cada servidor y decide la ventana; hay servidores con versiones antiguas del stack y cambios propios sin subir; PR, solo con Carlos presente.
- **Siguiente:** mirar primero qué hay ya (cómo se actualiza hoy z4stack en su documentación y qué diferencias hay entre servidores), y con eso el mapa de opciones.

