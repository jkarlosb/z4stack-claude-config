---
name: z4-migracion-web
description: Migrar o mover una web de Z4 de un servidor u hosting a otro (también a z4stack, un cambio de proveedor o de IP) - qué protocolos de Drive leer, qué comprobar antes, la copia, las pruebas, el corte y la vuelta atrás. Úsala siempre que se hable de migrar, mover, trasladar o cambiar de servidor una web, antes de proponer el plan, y al retomar una migración a medias.
---

# Migrar una web
**Empieza por el [Protocolo de migración de webs](https://docs.google.com/document/d/1Bo5gOtsx87HFUmUby-6q_NipNL1-WpW4rGPE-AXEZa8/edit): elige el camino y síguelo entero.** Si algo de esta skill no cuadra con él, para y díselo a Carlos. Lo de abajo es el detalle.

**Los pasos viven en Drive; se leen enteros, con sus enlaces, antes del plan:**
1. Destino con z4stack: [z4stack](https://docs.google.com/document/d/1zjYVqCUAz22FmiwzTeQGCyF6rxnRgGojYRnCgbSCmUs) → «[Proto] Cómo hacer el deployment de z4stack» → «Opción 1» (stack vacío para una web ya creada).
2. Copia y cambio de IP: [Migraciones web](https://docs.google.com/document/d/1nTrFYUfn0PGmAVBxnqNR_J7pSmQ5MigSsD1-cvWYsRk) → «Mover una web de un server a otro (migración) con acceso SSH» → «Pasos finales» → «Producción».
3. Servidor nuevo: [Protocolo de alta](https://docs.google.com/document/d/1D6YHZltvRB799abeK1seFcOSpnzEvn4syi4x-4xlu-0/edit). Base de datos grande: [MySQL](https://docs.google.com/document/d/1XEy_IF3A_aNlavZvAsXsYu_TnPc315Ybaq1liWMWFeM).
4. De un SiteGround a otro (dos Cloud o planes de la misma cuenta): [siteground.md](siteground.md), siempre antes del plan.

**Lo que se olvida (IAP, dic-2026):**
- Antes de cada fase, decir a Carlos sus pasos: sesión SSH abierta, KVM, firewall del proveedor, firmas.
- Destino cerrado al público (80 y 443) hasta el corte: un WordPress vacío deja su instalador abierto.
- Inventario del original en solo lectura: tamaño, versiones de PHP y de la base de datos, límite de subida, cron, redirecciones.
- nginx no lee `.htaccess`: traducir redirecciones y protecciones, y comparar cada URL con la original, despacio.
- MariaDB a MySQL: quitar la primera línea del volcado y probar antes solo la estructura.
- Reiniciar el servidor y ver que vuelven todos los contenedores.
- **El cuándo de cada paso (copia, pruebas, corte) lo decide Carlos.** Con todo preparado: «ya está todo listo, ¿cuándo lo hacemos? Te recomiendo <hora> por <motivo>, pero decide tú», en «Qué necesito de ti». Nunca programarlo ni aplazarlo por mi cuenta. (Carlos, 29-dic-2026: programé la copia de equipate77 para las 02:00 sin preguntarle.)
- La copia, con límite de velocidad; de noche es lo recomendable. Vigilar que la web original no se ralentiza.
- Antes de bloquear la web original: avisar a quien la edita y comprobar qué URL mira el monitor; si el bloqueo la afecta, cambiarla o pausarlo. En el historial de Site24x7 no pueden quedar caídas que no son reales (Carlos, 22-dic-2026: el corte de IAP bloqueó la página de acceso, que es la que mira el monitor, y saltó una falsa urgencia).
- Para probar la web nueva desde el Mac: Chrome con `--host-resolver-rules`, no `/etc/hosts` (Carlos, 22-dic-2026).

**El plan lleva una tabla «Fuera del protocolo»** (qué dice, qué se propone y por qué), y Carlos la aprueba antes de empezar.

**Corte:** fecha de Carlos; ensayo cronometrado antes; congelar la edición; última copia; comparar; IP en Cloudflare, la cambio yo con un token (skill `z4-cloudflare`); certificado; formulario, correo y Analytics (no perder ningún lead); el envío real, uno solo y sin bloqueador de anuncios; Claude comprueba después en Google Ads la hora del último aviso (`conversion_last_received_request_date_time`, skill `z4-sem`). Tag Assistant, solo si no llega. La vuelta atrás, escrita antes de empezar.

**Antes del corte y de cada prueba real:** leer entero el bloque de pendientes de la web y marcar uno a uno lo aprobado para la migración; lo que no esté hecho se le dice a Carlos antes. (IAP, 23-dic-2026: la clave del captcha y Tag Assistant se quedaron sin hacer.)

Workers y `memory_limit` de PHP: calcularlos (HZ492 → PHP Workers), nunca los del `.dist` ni menos que en el origen. Cotejar el último punto del apartado B (optimización).

**Al documentar:** todo lo hecho, en el historial, y lo que se salga del protocolo, remarcado («Fuera del protocolo»). En cada protocolo usado, una nota con la fecha, quién lo usó y el enlace a ese registro.

**Nada más cortar, el nombre clave entra en el servidor nuevo en los tres sitios a la vez:** fila de Z4 Servers, alias de `~/.ssh/config` de agent-hz498 y ficha de la web; el servidor viejo pasa a `<web>-viejo-<ID>` y no queda ningún alias «-nuevo». Se comprueba con `z4-servers-revisa.py --sin-ssh` (0 diferencias) y una conexión de lectura a cada alias. (30-dic-2026: en equipate77 se puso al día la hoja y `equipate77-hz487` siguió entrando en el sitio viejo.)

**Después:** copias automáticas, Site24x7, `z4-servicios-contratados`, documentación, quitar las llaves temporales; el hosting antiguo, intacto un par de semanas y luego `z4-baja-web`.
