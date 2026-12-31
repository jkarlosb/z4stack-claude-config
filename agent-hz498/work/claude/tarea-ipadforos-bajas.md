# Tarea: iPadForos, borrar las cuentas de quien lo pide, con protocolo y skill
Chat: «iPadForos bajas - Borrar cuentas que lo piden y hacer protocolo · 813d4d07» — https://claude.ai/code/session_01RiKWLmwqCQHEnVGAASHG3Z — id local `813d4d07-853f-5589-8081-b1dfce2b72aa`. Creado el 31-12-2026, 01:16.
**Sin nicks, correos ni IPs en este fichero:** se respalda en GitHub. La lista está en el chat (cuentas u1 a u9).

## Objetivo (Carlos, 31-dic-2026)
Ocultar o eliminar los hilos que piden una baja; borrar a esas personas sin dejar rastro, salvo sus mensajes públicos, con un nick nuevo que elige Carlos; añadir a la persona que dio por correo. **Antes de borrar, pasarle la lista** (nicks, privados, IPs). Registro en un tar.gz en el servidor. Protocolo y skill.

## Hecho (solo lectura, nada cambiado en el foro)
- 7 hilos encontrados desde fuera: t114839, t227078, t227079, t227084, t227088, t227092, t227133. Miradas las 5 páginas de Sugerencias y 9 de 75 de Presentaciones, por título.
- 8 cuentas en esos hilos (u1 a u8) y u9, solo el correo. El caso de agosto de 2022 del historial nunca se hizo.
- Código oficial de phpBB 3.0.12: `user_delete('retain')` no quita `poster_ip`, citas ni tablas de módulos; los privados ya entregados se quedan en el buzón del otro, con autor anónimo.
- Borradores: `foros-hz470/20261231-bajas-usuarios/` (protocolo y skill). Ficha `fichas/.claude/ipadforos.com.md`, creada.

## Aprobado por Carlos (31-dic-2026)
- **Nunca borrar mensajes públicos cuando alguien pide la baja («nunca jamás, prohibido»). El nick se cambia siempre.** Vale también para u7, que pide borrarlos.
- **Los hilos se ocultan**, ya con los nicks nuevos. **No se avisa a nadie, nunca.** u1 también se da de baja.
- Nicks que parezcan de personas reales; los primeros que propuse, rechazados.
- OK a crear el documento del protocolo y la skill (enseñar su texto antes de instalarla). OK a tachar la contraseña y el correo en Drive, sin recordárselo después. **Hecho el 31-12-2026, 01:31, como sugerencia** (PHPBB. For dummies y Red de foros).

## Espera respuesta de Carlos (lista [2])
Última letra de bloque usada: L. Nicks nuevos; nivel estándar para foros; control para no pedir root sin mirar el nivel; copia bloqueada.

## Siguiente paso exacto
Con el nivel estándar instalado (o root si Carlos lo prefiere): buscar en la base de datos (todos los mensajes y los privados a administradores, los 8 foros), sacar el listado a una carpeta de root en foros-hz470 y dar a Carlos la orden para leerlo. Nada se cambia hasta su OK a esa lista. Después, crear el documento y la skill.
