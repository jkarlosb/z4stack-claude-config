# De un SiteGround a otro (dos Cloud o planes de la misma cuenta)
(Carlos, 27-dic-2026. **Sin ensayar todavía:** el primer uso es el ensayo con equipate77.com; lo que falle se corrige aquí y, ya probado, se lleva a Migraciones web.)

**Protocolo (leerlo entero):** [Migración pasando por un dominio temporal](https://docs.google.com/document/d/1nTrFYUfn0PGmAVBxnqNR_J7pSmQ5MigSsD1-cvWYsRk/edit#heading=h.3t3vssk0jh75), de Maka. Correo: [Migración con Thunderbird, de SG a SG](https://docs.google.com/document/d/1veqo-IutKniFk6ne_SuH_3wdbxSbclm1Kxp6M6uk0Mo/edit#heading=h.33th8msrbwpa). No hace falta preguntar a SiteGround cómo se hace.

**Qué se mantiene de Maka:** sitio nuevo con dominio temporal, probar antes, cambiar el dominio principal al final y no tocar el original.

**Qué cambia, y por qué (decirlo a Carlos en «Fuera del protocolo»):**
- **Copia por SSH, no con UpdraftPlus.** No instala nada en la web viva, no pasa por PHP (sin cortes por tiempo ni memoria del Cloud), no necesita licencia ni panel de WordPress y se comprueba fichero a fichero. UpdraftPlus queda de reserva: es lo que hace una persona.
- **La base de datos conserva el dominio real.** Para probar, `WP_HOME` y `WP_SITEURL` en el `wp-config.php` nuevo; se quitan en el corte. Sobra la sustitución de URLs, que se deja restos (datos serializados, base64). Contrapartida: en la prueba, imágenes y enlaces pueden salir de la web original; que estén se comprueba comparando ficheros, no a ojo.

**Quién hace qué.** Carlos o Nuria, en el panel (Claude no entra: reCAPTCHA): crear el sitio con WordPress vacío y la misma versión de PHP, poner la CA de Claude, cambiar los dominios, crear buzones y certificado. Carlos: la firma y el token de Cloudflare (skill `z4-cloudflare`). Claude: lo demás.

1. **Antes:** memoria y disco del Cloud de destino; tamaño, PHP, cron, DNS y buzones; copia de ficheros y base de datos fuera de la web.
2. **Primera copia, de noche y de una en una:** `ssh <viejo> 'tar …' | ssh <nuevo> 'tar …'`, sin escribir en agent-hz498 y con límite de velocidad. Fuera, solo: cachés, copias (`updraft`, `ai1wm-backups`…), registros de errores y, hasta el corte, el conector de ManageWP. La base de datos, igual, con `wp db export -` y `wp db import -`, las dos con `--default-character-set=utf8mb4`: sin eso los emoticonos llegan como «?» y las filas cuadran igual (equipate77, 29-dic-2026). Comparar con `CHECKSUM TABLE`, no solo contando filas.
3. **`wp-config.php`: el de la web actual, entero, cambiando solo `DB_NAME`, `DB_USER`, `DB_PASSWORD` y `DB_HOST`** (Carlos, 29-dic-2026). Pasa de un sitio a otro sin mostrar valores y se compara ajuste a ajuste.
4. **Antes de abrir la copia:** sin correos (mu-plugin que los corte), `DISABLE_WP_CRON` y sin indexar. Una tienda copiada puede escribir a clientes o cobrar.
5. **Comparar:** número, tamaño y suma de ficheros; filas por tabla; páginas de `z4-web-paginas.py`; panel y captcha.
6. **Corte:** congelar la edición (y los pedidos), última copia de base de datos y de lo cambiado, soltar el dominio en el sitio viejo, ponerlo en el nuevo, quitar lo del paso 4 y las dos constantes, certificado, IP, cachés. Comprobar con `curl --resolve` antes de cambiar la IP.
7. **Después:** formulario y correo, licencias, cron, monitor, ficha, historial y Z4 Servers. Original intacto dos semanas.

**Lo que hay que ver en el ensayo, porque SiteGround no lo documenta:**
- Un dominio solo puede estar en un sitio (deducido): hay que soltarlo en el viejo antes de ponerlo en el nuevo. Ahí no se puede elegir un dominio temporal de SiteGround, [solo al crear el sitio](https://www.siteground.com/kb/change-domain-name): preparar uno nuestro (`xxx.z4st.com`). Medir cuánto dura el corte.
- Qué pasa con los **buzones** del sitio viejo al cambiarle el dominio: si se renombran o se borran. Hasta saberlo, mensajes copiados antes del corte (equipate77, muriblat).
- Si «Cambiar dominio principal» toca la base de datos, y si se puede deshacer: es la vuelta atrás.
