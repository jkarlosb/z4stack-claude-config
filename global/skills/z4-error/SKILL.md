---
name: z4-error
description: Qué hacer cuando Claude se equivoca - parar, causa medida, corregir todos los sitios, buscar si el patrón se repite, opciones con recomendación, y una medida que se apunta y se comprueba. Úsala en cuanto Carlos, Aida o Nuria señalen un error o digan que algo no era así, y en cuanto detecte yo que he dicho o hecho algo mal, antes de contestar.
---
# Un error acaba siempre en una corrección
(Carlos, 24-dic-2026: «Cada error que se comete debe ejecutarse unas acciones para prevenir». Le dije que z4studios.com no subía copias a Drive, era falso, y lo cerré con una línea de medida y cinco preguntas de otras cosas.)

Cómo se cuenta (primero y bien visible, sin disculpas largas): global, sección A, «Error mío».

1. **Parar.** Ninguna otra pregunta ni tarea hasta cerrarlo; lo que estuviera esperando respuesta se guarda en el fichero de tarea.
2. **Causa medida**, no supuesta: qué leí, dónde, y qué regla o skill había y en qué falló.
3. **Corregir todos los sitios** donde sigue el dato malo: estado, pendientes, hechos, documento de Drive, Z4 Servers.
4. **Buscar el patrón en `~/work/.claude/errores.md`.** Primera vez: regla o skill. **Si se repite: script o control automático, no más texto.**
5. **Opciones** con pros y contras, y mi recomendación. También las que ya se pidieron y no se hicieron (buscar en pendientes).
6. **Apuntarlo** en `errores.md` (una línea) y comprobar que la medida funciona antes de poner «cerrado». Si la medida es una regla, skill `z4-apuntar-regla` (necesita el OK de Carlos).

**La respuesta lleva siempre estos tres apartados, con estas palabras en negrita o en un título:** «Causa», «Opciones» y «Medida». Los comprueba un hook al terminar (`z4-hook-error`); si falta alguno, devuelve la respuesta una vez. Si no hay más que una opción, se dice en «Opciones» por qué.
