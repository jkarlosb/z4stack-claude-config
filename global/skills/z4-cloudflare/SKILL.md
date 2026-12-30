---
name: z4-cloudflare
description: Mirar o cambiar algo en Cloudflare para una web de Z4 (DNS, nube naranja, IP, modo SSL, vaciar la caché, reglas, WAF, Workers, analítica) sin darle trabajo a Carlos - enlace de token con los permisos ya puestos, dónde se guarda, cómo se usa por la API y cómo se cierra. Úsala siempre que una tarea (migración, caída, bots, correo, certificado, web nueva) necesite tocar Cloudflare, y siempre antes de pedirle a Carlos un paso en su panel.
---

# Cloudflare: lo hago yo con un token
(Carlos, 30-dic-2026: «para que la próxima vez que necesites algo de CF me pases eso, lo creo y lo haces tú, es lo que necesitamos para que no trabaje tanto yo». Salió del corte de equipate77.)

1. **No le paso pasos del panel: le paso un enlace de token con los permisos ya puestos**, él lo crea y lo hago yo. Si es un solo clic, le digo las dos opciones: puede tardar menos él.
2. **Antes, mirar si ya hay uno** (`ls ~/.config/z4/ | grep cloudflare`). El de IAP: `~/work/.claude/pendientes-token-de-cloudflare-de-iap-con-escritura.md`. No se usa el de una web para otra.
3. **Solo los permisos de esa tarea.** El enlace ([documentación](https://developers.cloudflare.com/fundamentals/api/how-to/account-owned-token-template/)) no fija zona, IP ni caducidad, y **sale con todas las zonas**. Se le recuerda siempre: solo la zona de esa web, IP `54.38.78.60` y caducidad corta.
   Enlace: `https://dash.cloudflare.com/profile/api-tokens?permissionGroupKeys=<JSON codificado>&accountId=%2A&zoneId=all&name=<web>-<tarea>`. JSON usado el 30-dic-2026: `[{"key":"zone","type":"read"},{"key":"dns","type":"edit"},{"key":"zone_settings","type":"edit"},{"key":"cache","type":"purge"}]`. Una clave mal escrita se ignora sin avisar: se le dice qué permisos tienen que salir.
4. **Lo guarda él** en `~/.config/z4/cloudflare-<web>`, con la orden del global (sección H, «Secretos que me tiene que dar Carlos»). Nunca por el chat ni por Telegram.
5. **Comprobar antes de usarlo, solo leyendo:** `/user/tokens/verify` y `/zones`: tiene que salir una sola zona. Si salen más, se para y se le dice. El token va por la entrada de `curl` (`-K -`), nunca en la línea de órdenes.
6. **Cada uso, solo para lo aprobado.** Antes de cambiar algo se guarda el valor anterior (el DNS entero, en un fichero 600) y se escribe la vuelta atrás.
7. **Al terminar:** borrar el token del servidor y avisar a Carlos para que lo revoque.

**Lo que ya se sabe**
- Z4 tiene dos cuentas y no se deduce por los NS: global, sección F.
- Ficheros privados que se ven desde fuera y cómo comprobar una purga: global, sección H.
- Modo «strict»: si el servidor nuevo aún no tiene certificado válido del dominio, la web da error 526.
- Bots y reglas: skill `z4-bots-web`. Migraciones: skill `z4-migracion-web`.
- Documentación de Z4: [CDN, DNS y dominios → Cloudflare](https://docs.google.com/document/d/1I5ZNMf924olr6S53iQMvNFdDeeeuSfpyMT5mimGhzms/edit?tab=t.0#heading=h.6s1u36bfj11) (nube, reglas, caché, WAF, Sucuri, error 524); [Problema SSL con Cloudflare](https://docs.google.com/document/d/1c64ouibsUl_8E22v87xhRqrzJJCd4kXi2la2x2qiY_w/edit?tab=t.0#heading=h.2tr5t7i5tzqq); [CDN en z4stack](https://docs.google.com/document/d/1zjYVqCUAz22FmiwzTeQGCyF6rxnRgGojYRnCgbSCmUs/edit?tab=t.0#heading=h.x48b9esgqh4s). El «protocolo cf» de ese primer documento solo tiene un enlace: no hay protocolo de Drive escrito.
