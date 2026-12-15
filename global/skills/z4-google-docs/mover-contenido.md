# Mover contenido de un documento a otro
(Carlos, 15-dic-2026: el proyecto clubagencias salió de «EC parte 1» a su propio documento.)

En el documento antiguo quedan **solo los títulos** y una nota arriba con el enlace al nuevo: quien llegue por un enlace viejo ve que se ha movido.

1. **Copiar** el contenido al documento nuevo. No se escribe nada nuevo en el antiguo.
2. **Comprobar que está todo antes de borrar:** comparar con un script el texto de los dos (líneas que faltan en el nuevo), el número de títulos y el de imágenes. Si algo no cuadra o no se puede contar, se dice y no se borra.
3. **Nota en el antiguo**, justo debajo del título de la sección: «<chip de fecha> <autor>: Proyecto e historial movidos a: <enlace>» y «¡¡No escribir debajo!! (antiguo historial):».
4. **Vaciar la sección antigua, siempre como sugerencia** y con OK de Carlos: se quita todo lo que no sea H1 a H6 (texto, listas, imágenes, títulos vacíos). El estilo «Subtítulo» no es un título: en EC parte 1 hay 388 párrafos de texto así. Se conservan los títulos y la nota.
   - `~/claude-config/scripts/z4-gdocs-vaciar.py` genera el lote de borrado; primero sin `--salida` (solo cuenta) y con `--imagenes N` (las del documento nuevo: si el antiguo tiene más, se para). El lote se manda con `update_doc` en modo SUGGEST y con `requiredRevisionId`.
   - **Número de versión:** con `--json`, el que imprime el script. Con `--clave` no vale en el conector («The provided revision ID is invalid»: cada cuenta tiene el suyo). Entonces: mandar solo el tramo más pequeño sin versión, volver a pasar el script para ver que las posiciones no han cambiado, y mandar el resto con la `requiredRevisionId` de esa respuesta. Al final, releer y contar lo que ha quedado marcado dentro y fuera de los tramos. (15-dic-2026)
   - Estructura del documento: `--json` con la salida guardada de `read_doc`. Si es tan grande que `read_doc` corta la conexión (EC parte 1, 54 MB), `--clave` con la cuenta de servicio de lectura (`~/.config/z4/google-lector-docs.json`), y el documento compartido con ella como comentador: un lector no ve las sugerencias y las posiciones no cuadrarían. Nunca calcular posiciones a ojo: debajo hay otros proyectos.
5. **Punteros:** buscar quién enlaza a la sección antigua (Índice General, Z4 Servers, ficha del cliente, CLAUDE.md y pendientes) y proponer el cambio al documento nuevo.
6. **Avisar al equipo por Telegram** con el enlace al documento nuevo y la frase «escribid ahí, ya no en el antiguo» (`.claude/telegram.md` de agent-hz498).
