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

## Programa de bajas (31-dic-2026, tarde; escrito, SIN instalar)
- `claude-config/foros-hz470/scripts/`: `z4-foro-baja` (prueba, copia, hacer, comprueba, deshacer; cifra solo Carlos; caduca por cron), `z4-instala-foro-baja.sh` y `z4-foro-lista` ampliada (`estructura`, busca también por `username` y mensajes de invitado). Commit «feat: z4-foro-baja da de baja…», subido.
- Pruebas en el scratchpad (`db/`, base inventada): baja completa, tres tandas y vuelta atrás idéntica; cifrado y caducidad, bien. Fallo encontrado y corregido: al deshacer una tanda parada antes de escribir se repetían filas en tablas sin clave. Repetidos 49 cortes: siempre vuelve igual. 13 rechazos, bien.
- Hilos enteros: t103852, t114839, t226604, t227078, t227079, t227084, t227088, t227092, t227133 (ipadforos) y t14535 (foroipod). **En hilos de otra cosa, solo los mensajes:** p28375 y p28384 (t5099, ipadforos); p93288, p94889 y p94984 (t12874, foroipod).

## Siguiente paso exacto
Pedidas dos firmas (lista [5], letras U a X): root corto (instalar, sacar `estructura` y repetir la prueba en local con ella) y `web-foros` (prueba, copia, hacer, comprueba). Primero u6 con t227088; si queda limpio, el resto. `mayfair` y `Squizo`: mirar en «prueba» que la palabra se refiere a la persona (`no-tocar`). Si n3 sale como invitado, hace falta un nick. Después: Carlos lanza `cifra`; borrar `peticiones-*/privados.txt` (dijo que no se revisan); skill (enseñar el texto), Z4 Servers, inventario de protocolos, historial de Red de foros.
