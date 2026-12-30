---
name: z4-mantenimiento-web
description: Mantenimiento de una web de Z4 (actualizar WordPress, plugins, temas o PHP; completo, o rápido por una vulnerabilidad; en staging o en producción) - qué protocolo de Drive toca según dónde está la web, qué mirar antes, qué necesita OK de Carlos y qué se olvida al cerrar. Úsala siempre que se hable de un mantenimiento, de actualizar plugins, temas, el core o PHP de una web, o de revisarla después, antes del primer paso, y al retomar uno a medias.
---

# Mantenimiento de una web
**Los pasos viven en Drive; se leen enteros, con sus enlaces, antes del plan:**
1. **Web en z4stack, servidor dedicado:** [Mantenimiento web en z4stack](https://docs.google.com/document/d/1VPylIUzypF1j3Sl0XR4hu1i5Ejc3O9U5wypTjxBNb-8/edit#heading=h.as0tvv71ie8j) → «Mantenimiento web completo (bare metal)».
2. **Las demás (SiteGround, Dinahosting, hosting del cliente):** [Nuevo Protocolo Mantenimiento Web GENERAL](https://docs.google.com/document/d/1neZWTbKjZT7XlEoIMMjBKYQoBmCB-fRLtz9U9aZts3I/edit#heading=h.78i1qkrmy8vx), de Maka. El [general anterior](https://docs.google.com/document/d/1bPtQcKbF9teKmezXafnHt4NyB9h_ORKTKB_DLPuTVMw/edit), solo para lo que el de Maka no explica (Akeeba, ManageWP, matrículas).
3. **No es WordPress:** [webs que no son WordPress](https://docs.google.com/document/d/1neZWTbKjZT7XlEoIMMjBKYQoBmCB-fRLtz9U9aZts3I/edit#heading=h.g342a3480jmh).
4. **Después, siempre:** [Revisión tras mantenimientos](https://docs.google.com/document/d/1neZWTbKjZT7XlEoIMMjBKYQoBmCB-fRLtz9U9aZts3I/edit#heading=h.5mdksnckqql8).
5. **Sin pasos escritos todavía:** z4stack en una VM («Protocolo no hecho») y el [mantenimiento rápido](https://docs.google.com/document/d/1VPylIUzypF1j3Sl0XR4hu1i5Ejc3O9U5wypTjxBNb-8/edit#heading=h.h5bzcadtji2z) (solo el plan general). Se lo digo a Carlos y le propongo un plan con copia y vuelta atrás; lo que funcione, al protocolo.

**Antes de empezar:**
- La ficha de la web en `~/work/fichas/.claude/`, si la tiene, y en Drive sus instrucciones propias («Mantenimiento específico» o «Antes de actualizar», con los hardcodeos) y sus últimos mantenimientos.
- PR: solo con Carlos presente y nunca mientras trabajan los redactores: avisar y esperar confirmación.
- Qué se actualiza y con qué prisa, y quién da el OK: [regla de mantenimientos](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.60738ma6ly60) (Carlos, 30-dic-2026).
- Si un plugin tiene un fallo explotable sin login, mirar si ya han entrado antes de actualizar (skill `z4-incidente`).

**Con OK de Carlos, aunque lo pida el protocolo:** cada fase en producción, `apt upgrade`, reiniciar un servidor y borrar copias.

**Si lo ejecuto yo:**
- En producción, los bloques del protocolo de z4stack piden escribir PROD en la terminal (`is_z4staging`). `agent-root` no tiene terminal y el bloque se cancela: acordar con Carlos cómo se hace, sin quitar la comprobación por mi cuenta.
- Si una orden falla, el resto del bloque no se ejecuta: comprobar que ha llegado hasta el final. (23-nov-2026, PR: un error cortó el reinicio y el vaciado de cachés.)

**Lo que se olvida:**
- Monitor de Site24x7: antes del corte, apuntar la URL que vigila y poner la portada; al reabrir, dejarlo como estaba.
- `/z4/web.original` guarda lo único que queda de los logs, los binlogs y las copias locales: mirarlo antes de proponer borrarla. (24-nov-2026: se perdieron así.)
- Revisarla yo con Chromium antes y después, con las mismas páginas: `~/claude-config/scripts/z4-web-paginas.py URL > lista` y `z4-web-revisa.py URL --lista lista --compra <producto> --capturas <carpeta>` (no envía el pedido). Mirar las capturas y contar todo lo que salga MAL. No sustituye formularios, correos ni GTM. (Carlos, 30-dic-2026)
- Probar el camino del lead: formulario, correo, captcha y GA4/GTM.
- Si se usó la licencia de JNews en otra web, devolverla a PR.
- La fecha, en [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0) → «Webs», que es la hoja que manda; los protocolos nombran la antigua.
- Registro en el historial de la web y aviso a Aida (skill `z4-entregar-tarea`).
