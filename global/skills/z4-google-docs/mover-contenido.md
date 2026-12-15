# Mover contenido de un documento a otro
(Carlos, 15-dic-2026: el proyecto clubagencias salió de «EC parte 1» a su propio documento.)

En el documento antiguo quedan **solo los títulos** y una nota arriba con el enlace al nuevo: quien llegue por un enlace viejo ve que se ha movido.

1. **Copiar** el contenido al documento nuevo. No se escribe nada nuevo en el antiguo.
2. **Comprobar que está todo antes de borrar:** comparar con un script el texto de los dos (líneas que faltan en el nuevo), el número de títulos y el de imágenes. Si algo no cuadra o no se puede contar, se dice y no se borra.
3. **Nota en el antiguo**, justo debajo del título de la sección: «<chip de fecha> <autor>: Proyecto e historial movidos a: <enlace>» y «¡¡No escribir debajo!! (antiguo historial):».
4. **Vaciar la sección antigua:** se quita todo lo que no sea título (texto, listas, tablas, imágenes y títulos vacíos). Se conservan los títulos y la nota. Con OK de Carlos.
   - Si `read_doc` funciona: `deleteContentRange` en modo SUGGEST, de abajo arriba.
   - Si el documento es tan grande que `read_doc` corta la conexión (EC parte 1, 54 MB): [vaciar-seccion.gs](vaciar-seccion.gs), que ejecuta Carlos en Extensiones → Apps Script. Primero `contar` (no cambia nada), se comparan las imágenes con las del nuevo, y después `vaciar`. Edita directamente, no sugiere; se deshace con el historial de versiones. Nunca calcular posiciones a ojo: debajo hay otros proyectos.
5. **Punteros:** buscar quién enlaza a la sección antigua (Índice General, Z4 Servers, ficha del cliente, CLAUDE.md y pendientes) y proponer el cambio al documento nuevo.
6. **Avisar al equipo por Telegram** con el enlace al documento nuevo y la frase «escribid ahí, ya no en el antiguo» (`.claude/telegram.md` de agent-hz498).
