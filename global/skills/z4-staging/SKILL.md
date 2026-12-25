---
name: z4-staging
description: Montar, sincronizar o borrar un staging (copia de prueba) de una web de Z4, y montar un z4stack vacío donde meter una web ya creada - qué protocolo de Drive toca en cada caso, cómo evitar que la copia toque producción o escriba a clientes, y qué pasos antiguos no se siguen. Úsala siempre que haga falta un staging, una copia o un clon de una web para probar algo, o desplegar z4stack, antes del primer paso.
---

# Staging y z4stack vacío
**Los pasos viven en Drive; se lee entero el apartado que toque, con sus enlaces, antes del plan:**
1. **Copia de una web en z4stack para un mantenimiento, con su dominio original** (lo habitual, staging-hz499): [Preparar Staging](https://docs.google.com/document/d/1VPylIUzypF1j3Sl0XR4hu1i5Ejc3O9U5wypTjxBNb-8/edit#heading=h.prylo2i2lqer).
2. **z4stack vacío para meter una web ya creada:** [Opción 1 del deployment de z4stack](https://docs.google.com/document/d/1zjYVqCUAz22FmiwzTeQGCyF6rxnRgGojYRnCgbSCmUs/edit#heading=h.e7p2i4mhnbu4). El servidor, con la skill `z4-servidor-nuevo`; si es para mudar la web, `z4-migracion-web`.
3. **Staging con otro dominio** (cliente.z4st.com): [Crear staging server con z4stack](https://docs.google.com/document/d/1nTrFYUfn0PGmAVBxnqNR_J7pSmQ5MigSsD1-cvWYsRk/edit#heading=h.8sr777j3xpz8) y, si ya existe, [actualizarlo](https://docs.google.com/document/d/1nTrFYUfn0PGmAVBxnqNR_J7pSmQ5MigSsD1-cvWYsRk/edit#heading=h.vfo0xfbba4e8).
4. **SiteGround:** [Hacer Staging rápido en SiteGround](https://docs.google.com/document/d/1neZWTbKjZT7XlEoIMMjBKYQoBmCB-fRLtz9U9aZts3I/edit#heading=h.797pb5j57t93).

**Antes de encender la copia, que no pueda tocar nada real:**
- Correo de salida cerrado, y comprobado desde dentro del contenedor.
- Parados: tareas programadas, copias a la nube, renovación de certificados, Cloudflare, ManageWP y la pasarela de pago.
- Cerrada al público, con contraseña o por IP: lleva datos reales de clientes.

**Antes de cada orden que borra o para algo, comprobar en qué servidor estoy:** las rutas son las mismas en staging y en producción.

**Pasos antiguos que no se siguen; se lo digo a Carlos con la alternativa:**
- Copiar una llave privada a producción o entre servidores: accesos con `z4-accesos-servidor`.
- Editar en producción el script de copias para excluir carpetas: hacer la copia aparte.

**`docker system prune -af`: parar y preguntar a Carlos.** Migraciones web lo manda (p. ej. «Opción 1. Staging completo») y `work/CLAUDE.md` lo prohíbe en todos los servidores. Al llegar a ese paso no se ejecuta: se lo enseño con las dos citas, qué borraría en ese servidor y la alternativa (quitar las imágenes de una en una, skill `z4-espacio-disco`), y le sugiero reflexionar y dejar la decisión apuntada en el protocolo. (Carlos, 25-dic-2026: «Ahora no puedo decidir, prefiero hacerlo con contexto en medio de un staging».)

**Al terminar:** registro en el historial de la web y en el del servidor. Con Carlos: hasta cuándo se queda el staging y quién lo borra.
