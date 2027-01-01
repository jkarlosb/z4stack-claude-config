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

- **31-dic, 02:2x:** controles instalados por Carlos; OK a instalar el estándar en foros; **copia cifrada de 3 años: sí** (la frase la escribe Carlos en el servidor); la copia de 2022 en Drive se queda; migrar a wpForo, poco probable. **«Todo lo que vayamos haciendo ve dejándolo en el protocolo actualizado para la próxima vez».**

## Hecho el 31-12-2026
- `agent-web` en foros-hz470 (02:27; `web-foros` caduca a las 04:24; instalación en `/root/z4-alta-agent-web-20261231`). `z4-foro-lista` va por la v4 (igual que el repo).
- Listas (root, foros-hz470): `/root/z4-bajas-foros/lista-20261231-023325/lista.txt` (u1 a u9), `lista-20261231-024026/lista.txt` (n1 a n5) y `peticiones-20261231-024114/privados.txt`. Los 9 nicks, libres.
- u9 no tiene mensajes: no necesita nick. u3 volvió a entrar en abr-2026. u1 tiene otro hilo de petición: t103852.
- **Protocolo en Drive:** https://docs.google.com/document/d/18UcDcflPppckK3L-5r90rzs3UEt-udr9o9lhGxhscKE/edit (propietaria agent-claudina, edición directa). Enlazado desde PHPBB. For dummies (sugerencia) y desde el historial de Red de foros (sugerencia). El borrador local ya no se usa.

## Contestado a la lista [4] (31-dic-2026, tarde)
OK a la lista u1 a u9 (escribir y probar el programa; instalarlo y ejecutarlo pide firma). u3: seguir con su baja. Personas nuevas: las cuatro (n1, n2 y las dos de foroipod) con los nicks propuestos; volver a buscar n3; la de t1464, fuera. **No revisar los privados que hablan de bajas.** OK al cambio del global y a la línea de work/CLAUDE.md (hechos). Índice del protocolo: pidió el enlace. Última letra de bloque: T; última lista: [4].

## Programa de bajas (31-dic-2026)
- `claude-config/foros-hz470/scripts/`: `z4-foro-baja` (prueba, copia, hacer, comprueba, deshacer; cifra solo Carlos; caduca por cron), `z4-instala-foro-baja.sh` y `z4-foro-lista` ampliada (`estructura`, busca también por `username` y mensajes de invitado). Commit «feat: z4-foro-baja da de baja…», subido.
- Pruebas en el scratchpad (`db/`, base inventada): baja completa, tres tandas y vuelta atrás idéntica; cifrado y caducidad, bien. Fallo encontrado y corregido: al deshacer una tanda parada antes de escribir se repetían filas en tablas sin clave. Repetidos 49 cortes: siempre vuelve igual. 13 rechazos, bien.
- Hilos enteros: t103852, t114839, t226604, t227078, t227079, t227084, t227088, t227092, t227133 (ipadforos) y t14535 (foroipod). **En hilos de otra cosa, solo los mensajes:** p28375 y p28384 (t5099, ipadforos); p93288, p94889 y p94984 (t12874, foroipod).

## Hecho en producción el 31-12-2026, 17:42-18:09 (con OK de Carlos)
- Instalado (3 versiones; la buena, 17:57; fuente en `/root/z4-foro-baja-20261231c`, lo anterior en `/root/z4-instala-foro-baja-bck-*`). Antes, probado con MariaDB 5.5.64 y la estructura real: corregidos `phpbb_tags` (clave única), `phpbb_thanks_un`, `user_description` y los enlaces codificados `http&#58;//` (commits «ajustes a la estructura real» y «enlaces codificados»).
- Copias enteras de los dos foros: `/root/z4-bajas-foros/completa-*-20261231-1757*.sql.gz` (se borran solas a los 7 días).
- **12 personas dadas de baja:** u6 con t227088 (`trabajo-20261231-175817`) y u1-u5, u7-u9, n2, n4, n5 con 8 hilos y 5 mensajes (`trabajo-20261231-180522`). Deshacer: `z4-foro-baja deshacer`, de la última a la primera.
- Desde fuera: hilos 404, perfiles nuevos 200, perfil viejo 404, webs 200.
- **Sin hacer: n1 y su hilo t226604.** Tiene cargo (moderador en «Noticias» y «Envío de noticias», 4.448 mensajes, última visita dic-2015): el programa se paró solo. Decide Carlos.
- Restos: el correo de u1 en 1 mensaje (no se sabe cuál; no sale a un visitante en t22142); el nick de u3 en 4 mensajes, solo en enlaces a Photobucket (p439355, p485202, p487011, p487535); `phpbb_sessions.session_page` son mis visitas (caducan en 1 h).
- Resultado final de `comprueba` (13 min): limpio salvo lo anterior y `foroipod.com/httpdocs/modules/upgrade_data/names.txt`, que contiene uno de los dos nicks (sin mirar: hace falta root; quizá una lista de nombres sin relación).
- **Programa ampliado en el repo, probado y SIN instalar:** líneas `cargo <clave>`, `correo <clave>` y `enlaces <clave>` (valen para bajas ya hechas). `comprueba` dice en qué mensajes y no cuenta las visitas.
- Skill `z4-baja-usuario-foro` instalada y en la lista de skills. Drive: protocolo y Red de foros (sugerencia) al día.
- n3: «da igual, no hagas más». Skill: OK, siempre con enlace al protocolo. Índice: hecho por Carlos.

## Contestado a la lista [7] (1-ene-2027, 20:5x)
n1: sí, quitarle el cargo y darle de baja; **al protocolo: cualquier cargo se quita**. Correo de u1: **no se toca** («eso es su problema; si quiere, que lo pida»). Enlaces de u3: **se quedan**. «Estamos haciendo sobreingeniería, solo lo mínimo.» Carlos hizo `cifra` el 1-ene a las 20:48 con 2 tandas (`cifrada-20270101-204849.tar.gz.gpg`). Mover los documentos: recordárselo por Telegram el 12-ene. Firma `root-foros` del 1-ene, +40m.

## Hecho el 1-ene-2027
- 20:54-20:59: baja de n1 con `cargo` y su hilo t226604 (`trabajo-20270101-205432`; copia entera `completa-ipadforos-20270101-205359`). `comprueba` a las 21:14, con las 13: limpio salvo lo ya decidido y lo de abajo.
- Protocolo al día (cualquier cargo se quita; correos y enlaces se quedan; Google, nada). Red de foros: entrada del 1-ene con Resumen y «Resuelto» en la del 31-dic (sugerencias). Aviso de Telegram del 12-ene a las 09:42 (`mover-documentos-20270112`).
- `names.txt` de foroipod: lista genérica de 241.393 nombres; no es nada suyo.

## Siguiente paso exacto
Espera a Carlos (lista [8]): 1) quitar el nick antiguo de n1 (línea 4) de `ipadforos.com/httpdocs/modules/liveblog-users`, que se descarga desde fuera, y lanzar `cifra` para la 3.ª tanda. Órdenes en el chat, bloque AD. 4 usuarios tienen su perfil antiguo como «última página vista» (`user_lastpage`, 2012-2013; no se ve desde fuera): se deja. Al contestar: «Resuelto» en la entrada del 1-ene de Red de foros, y cerrar la tarea y el pendiente 26. Última letra de bloque: AE; última lista: [8].
