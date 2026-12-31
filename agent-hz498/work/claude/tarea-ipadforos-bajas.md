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
- **Contestado a la lista [2] (31-dic-2026):** OK al control automático (root sin explicar el estándar); OK a una cuenta nueva y vacía por persona; nicks aprobados, menos el de u9, que da Carlos (están en el chat, tabla del bloque J); OK a preparar y probar el nivel estándar para foros-hz470 (instalarlo, con otro OK); OK a la copia de trabajo, 7 días como mucho.

## Espera respuesta de Carlos
Copia bloqueada de 3 años: pide saber si le da trabajo. Última letra de bloque usada: L; última lista: [2].

## Preparado el 31-12-2026 (sin instalar)
- **Control:** `claude-config/scripts/z4-hook-root.py` + `agent-hz498/scripts/z4-instala-hook-root.sh`. Va junto con `z4-hook-error`, aprobado el 24-dic y nunca instalado. Lo instala Carlos en agent-hz498.
- **Estándar de foros:** `agent-hz498/scripts/z4-alta-agent-web-foros.sh` (principal `web-foros`) y `foros-hz470/scripts/z4-foro-lista` (esquema, peticiones, nicks, personas; solo lee). Probado con una MariaDB 11.8 temporal y el esquema oficial de phpBB; falta la 5.5 de verdad.
- **En dos fases, a propósito:** primero el listado; la orden que hace las bajas (`z4-foro-baja`) se escribe con el esquema real delante y se instala con otro root corto.
- **Copias antiguas con estos datos:** `hz401/docker.tgz` en Drive, «Backups webs» (29-ago-2022, 110 GB, los 8 foros). Avisado a Carlos; sin decidir.

## Siguiente paso exacto
Con el OK y los certificados `root-foros` y `web-foros`: instalar con agent-root (los 3 ficheros a una carpeta de root), añadir `Host foros-hz470-web` a `~/.ssh/config`, probar, y lanzar `esquema`, `peticiones`, `nicks` y `personas` (los datos, por la entrada). Dar a Carlos la orden para leer `lista.txt`. Nada se cambia hasta su OK a esa lista. Después, `z4-foro-baja`, el documento y la skill. Último: apuntar el acceso (skill `z4-accesos-servidor`, punto 6).
