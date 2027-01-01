# Prioridades de pendientes — agent-hz498 (proyecto `~/work`)

Índice por orden de prioridad de lo abierto en `.claude/pendientes.md`. Creado el 20-dic-2026, 04:07, por petición de Carlos («debería haber un índice de prioridades con punteros y, cuando tengas dudas, me pides que te diga el orden»). Chat «Listado de tareas pendientes · 322057bf», https://claude.ai/code/session_01RiKWLnC1Ed5UCLhzgm7pni, `claude --resume 322057bf-4783-501e-9443-c3ebf2704706`.

**Cómo se usa:**
- **Agrupado por tareas** (Carlos, 20-dic, 20:1x: «agrupa tareas… se hacen a la vez de forma consecutiva»; «ahora se ve mejor el bosque»). Cada tarea junta los puntos que se hacen en el mismo sitio o necesitan lo mismo de Carlos, y se hace en un chat, punto tras punto, en el orden en que salen. Un punto nuevo va dentro de la tarea a la que pertenece; si no encaja en ninguna, al final de la lista y se pregunta su puesto.
- Cada punto dice el **problema y el objetivo en una o dos frases** (regla J del global) y lleva el puntero a su bloque, que es donde está el detalle. Aquí no se copia nada del bloque.
- **Los puntos y las tareas se citan por su título, no por su número**, porque los números cambian al reordenar.
- **El orden lo decide Carlos.** No reordeno por mi cuenta. **El puesto de un punto nuevo lo elijo yo y lo digo**, salvo que Carlos lo indique o lo pregunte (Carlos, 27-dic-2026: «Me da igual, eso ponlo donde tu veas a no ser que yo te indique o te pregunte»; «Para todos»). **Nunca le pregunto el puesto de la tarea que estamos haciendo en el chat:** su puntero va al final de su grupo y solo se pregunta si se deja para otro momento. (Carlos, 24-dic-2026: «si estoy con ella no me importa dónde esté y no quiero que se me pregunte».)
- Antes de decir el estado de un punto, leo **entero** su bloque (sin recortar líneas) y su fichero de tarea si lo tiene. Lo cerrado sale de aquí.
- Las tareas `tg-*` que lleva otra sesión salen con su nombre; su estado lo da esa sesión.
- **Todo pendiente abierto está aquí** (Carlos, 20-dic: «todas las pendientes deben estar ahí para poder hacerlas»): cada bloque de `.claude/pendientes.md`, de los `pendientes.md` de cada servidor y de los ficheros `tarea-*.md`. Recuento del 20-dic, 13:3x: 64 bloques en 6 ficheros, más 2 ficheros de tarea; todos tienen puntero aquí o están en «Salido de la lista». El 20-dic, 14:4x, 3 bloques más (SEO y SEM, contable y comercial): 67. Lo comprueba `sync.sh` (aviso de bloques sin puntero).

Base: la lista [12] del 19-dic (chat «Forma de trabajar · 5f08a294»; Carlos, qn12: «orden sin cambios»), reordenada por Carlos el 20-dic, 04:0x, y agrupada en tareas el 20-dic, 20:2x (Carlos, qn7: «está genial, puedes aplicar»). Al agrupar subieron con su tarea, con OK de Carlos: los cabos de ACF y el incidente del 12-dic (a «PR con Carlos delante»), agent-hz511 (a «Continuidad de agent-hz498») y Z4 Servers, paso 5 (a «Acceso de Claude a todas las webs»). El agente comercial se quedó abajo.

## Sin ordenar aún (Carlos, 24-dic: «para que no se me olvide»)
Va arriba para que se vea, no porque sea prioritario. Falta que Carlos diga de cada uno el problema, el objetivo y el puesto; al hacerlo, sale de aquí y va a su tarea.
- **Sistema de compra de dominios con IA.**
- **Sistema de ruleta.**
- **Sistema blockchain.**
- Puntero de los tres: pendientes-sin-ordenar-aun.md → «Sin ordenar aún: compra de dominios con IA, ruleta y blockchain».
- **Una ficha por web, con hooks que obliguen a leerla y a ponerla al día** (Carlos, 24-dic; la lleva el chat «Caída IAP en nuevo server · 39ec675c»).
  - Problema: se entra en las webs sin leer su documentación y a veces no queda escrito lo que cambia.
  - Objetivo: que cada web tenga su ficha al día y que sea imposible trabajar en ella sin leerla ni cerrar sin revisarla.
  - Puntero: pendientes-una-ficha-por-web-con-hooks-que-obliguen-a.md → «Una ficha por web, con hooks que obliguen a leerla y a ponerla al día».

## 1. IAP (subida al primer puesto el 21-dic: Carlos, «ponlo en prioridades arriba»; el puesto exacto lo he elegido yo: es VIP y se está cayendo ahora)
Por qué juntos: es la misma web; las caídas y los cabos se cierran de paso al migrar. La migración la pone en marcha Carlos («ya lo haré», 21-dic): no volver a preguntarle la fecha.
- **Migración de IAP a iap-hz512.**
  - Problema: la web está en iap-hz512 desde el 22-dic, 21:03; formulario real y panel probados el 23-dic; queda cambiar la clave del captcha (28-dic, 13:00, con Carlos) y la baja del hosting antiguo.
  - Objetivo: terminar A.4/A.5 (puerto y accesos) y migrar la web, probando después el camino del lead.
  - Puntero: pendientes-migracion-de-iap-a-iap-hz512.md → «Migración de IAP a iap-hz512» → «Relevo (15-dic)».
- **Caídas de IAP del 18 al 21-dic: respuesta de Dinahosting.**
  - Problema: el servidor compartido de Dinahosting se satura y tumba la web; la del 21-dic (20:45-21:04) fue la más fuerte. Vuelve sola, pero puede repetirse.
  - Objetivo: leer lo que conteste Dinahosting (lo lleva Carlos) y contrastarlo con los registros; se cierra al migrar.
  - Puntero: pendientes-caida-corta-de-iap-del-20-dic.md → «Caída corta de IAP del 20-dic…».
- **IAP, cabos del parche del 19-dic.**
  - Problema: Google Ads no apunta los envíos del formulario de contacto («Configuración errónea», 0 en 30 días; visto por Aida el 21-dic), falta saber por qué, y que las reseñas se ven bien (Nuria); la copia del parche sigue en el hosting.
  - Objetivo: cerrar esas dos comprobaciones y borrar la copia el 18-ene-2027, con OK de Carlos.
  - Puntero: `.claude/tarea-iap-parches.md` y pendientes-copias-de-antes-de-un-parche.md → «Copias de antes de un parche…».
- **SEM de IAP: mejoras por hacer** (añadido el 22-dic; el puesto lo he elegido yo, al final del grupo).
  - Problema: los anuncios de Display gastan sin traer formularios y salen en aplicaciones de citas y webs dudosas.
  - Objetivo: juntar lo que se vaya viendo, hacer un plan y decidir entonces cuándo y quién lo ejecuta (Carlos, 22-dic).
  - Puntero: pendientes-sem-de-iap.md → «SEM de IAP: mejoras por hacer».

## 2. PR con Carlos delante
Por qué juntos: todo es en hz492, donde Claude no entra sin Carlos presente; una sola sesión con él en vez de cinco. Lo de PR de «nginx en todos los servidores» puede ir aquí si Carlos quiere.
- **PR: acceso de diagnóstico de Claude y baja de la CA antigua.**
  - Problema: Claude no puede entrar en PR (la web n.º 1) ni para leer logs. En una caída depende de que Carlos esté. Además, la CA antigua de fichero sigue firmando los certificados de lectura de 4 servidores, y Carlos quiere darla de baja «ya mismo».
  - Objetivo: dar de alta `agent-diag` en PR con Carlos delante (solo lectura con un script fijo; ya está probado en staging-hz499 el 18-dic). Después, volver a firmar los 4 `agent` con la CA del Mac, quitar la CA antigua de cada servidor y mirar si `macconian` sigue con sudo en PR.
  - Puntero: pendientes-niveles-de-acceso-de-claude-acceso-de.md → «Niveles de acceso de Claude, acceso de diagnóstico a PR y Z4 Servers al día» → «Respuestas de Carlos a [1] (18-dic, 21:4x)».
- **PR, cajas de ACF: cabos menores** (lo grande, resuelto en producción el 17-dic, entre las 12:17 y las 12:20: ACF PRO 6.8.13.1, actualizado por Carlos).
  - Problema: quedan tres cosas pequeñas: preguntar a Laura si alguna noticia sigue sin ir ni con «Texto», borrar la copia de hz492 (`~/z4-acf-20261217/`) y valorar si se cambia la clave de la licencia (prioridad baja, Carlos).
  - Objetivo: cerrar la tarea `20261217-0734-correo-pr` y avisar al equipo.
  - Puntero: `staging-hz499/.claude/pendientes.md` → «PR: cajas meta que no dejan escribir» → «Queda».
- **Incidente de PR del 12-dic: lo que queda.**
  - Problema: el mu-plugin que frenó la caída por scraper está instalado, pero falta recontar sus filas y los puntos (b-d).
  - Objetivo: comprobar que sigue bien y cerrar el incidente.
  - Puntero: pendientes-incidente-de-pr-del-12-dic-2026.md → «Incidente de PR del 12-dic-2026…».
- **Cherry-pick de seguridad de z4stack a PR** (de «Preguntas sueltas de sesiones archivadas»).
  - Problema: no se sabe si se hizo.
  - Objetivo: comprobarlo en PR y hacerlo si falta.
  - Puntero: pendientes-preguntas-sueltas-de-sesiones-archivadas.md → «Preguntas sueltas de sesiones archivadas».
- **Filtro de Cloudflare y lista blanca de PHP del incidente del 2-dic, a PR** («IMPORTANTE», Carlos, 2-dic).
  - Problema: lo que se puso en z4studios.com tras su hackeo no está en PR.
  - Objetivo: llevarlo a PR (y después al resto).
  - Puntero: `z4studios-com-hz455/.claude/pendientes.md` → «Lo que queda del incidente del 2-dic».

## 3. Limpieza y rotación de copias en Drive
Por qué juntos: la misma unidad y las mismas cuentas.
- **Copias de las webs a Drive: que una web infectada no pueda tocarlas** (primero: Carlos, 21-dic, qn12; el inventario y la estrategia van antes que la limpieza, porque la rotación depende de qué cuenta pueda borrar).
  - Problema: las credenciales que suben las copias están en las webs y en sus servidores, y valen para toda la unidad: una web infectada podría leer o borrar las copias de todas.
  - Objetivo: una estrategia para que ninguna web pueda leer ni borrar copias, y decidir si staging-hz499 es el sitio desde el que subirlas.
  - Puntero: pendientes-copias-de-las-webs-a-drive.md → «Copias de las webs a Drive: que una web infectada no pueda tocarlas».
  - Incluye, para otro momento (Carlos, 27-dic): que las copias que Claude sube a mano salgan de agent-hz498 y no pasen por staging-hz499.
  - Aplazada por Carlos el 27-dic. Diseño guardado en [Backups](https://docs.google.com/document/d/1pxCY5h-yhZM8Sbgv2SA2cNXP7QdQSPup20KHnD6vC-g/edit#heading=h.9u7dxcq0bjyk).
- **Limpieza y rotación.**
  - Problema: la unidad «Backups webs» tiene ocupados 11 de 12 TB (dato de Carlos, 20-dic) y todavía no se rota nada. Además, hay webs activas sin copia reciente.
  - Objetivo: aplicar la regla de retención que ya está aprobada, para liberar espacio sin perder la última copia buena de cada web, y que toda web activa suba copia.
  - Puntero: pendientes-limpieza-y-rotacion-de-copias-en-drive-unidad.md → «Limpieza y rotación de copias en Drive, unidad «Backups webs»» → «Siguiente (sesión nueva, relevo del 19-dic 04:3x)».

- **Copias por niveles: menos copias en las webs que no son VIP** (Carlos, 31-dic-2026; puesto elegido por Claude: es de copias).
  - Problema: casi todas las webs copian a diario, cambien o no, y la hoja no dice cada cuánto ni si la copia llega.
  - Objetivo: que cada web copie según lo que cambia y lo que importa, y que el cómo y el cada cuánto estén en un solo sitio que vea el equipo.
  - Puntero: pendientes-copias-por-niveles-menos-copias-en-webs-no-vip.md → «Copias por niveles…» → «Siguiente».
- **El Correo del Orinoco: dejar el disco con margen** (copias ya en marcha y cuentas bloqueadas; 31-dic-2026; puesto elegido por Claude: es de copias).
  - Problema: el disco está al 87 % y, si se llena, la web cae (31-dic, 01:41). El registro de visitas no se rota.
  - Objetivo: quitar la web antigua de 17 GB, rotar el registro y corregir el guion de copias, y dejar muy pocas copias (OK de Carlos, 31-dic: base de datos al mes, ficheros cada seis meses, sin la copia que corta la web); falta su firma de root.
  - Puntero: pendientes-avisos-de-solid-security-telegram-parches-con.md → «El Correo del Orinoco sin copias desde dic-2025».

## 4. Continuidad de agent-hz498
Por qué juntos: es el mismo riesgo (si cae el servidor de Claude, se pierde todo); los `agent-*` caducan el 5-ene.
- **Contingencia: servidor de reserva agent-hz511.**
  - Problema: todo Claude vive en agent-hz498; si cae, se pierden las sesiones y los accesos aunque haya copia.
  - Objetivo: servidor de reserva agent-hz511. **Aplazado por Carlos el 31-dic: «cuando sea realmente necesario».** Certificados de lectura renovados hasta el 30-ene (31-dic). Uso de agent-hz511, decidido por Carlos el 31-dic, 15:13: Zecretario.
  - Puntero: pendientes-contingencia-y-mudanza-a-agent-hz511.md → «Contingencia y mudanza a agent-hz511» → relevo del 10-dic. Los `agent-*` caducan el 5-ene (hay un aviso el 28-dic). Con esto va el respaldo de `claude-config` frente a un force push desde un hz498 comprometido (pendientes-alta-de-agent-hz498.md → «Alta de agent-hz498: avance»).
- **Copia de agent-hz498: comprobar la corrección del script** (22-dic; puesto elegido por Claude: Carlos, «Decide tú»).
  - Problema: la copia avisaba cada noche de «1224 MiB» que no eran reales y su retención no borraba nada. La corrección está instalada desde el 22-dic, pero falta verla en una copia real.
  - Objetivo: ver que la copia de las 03:41 del 23-dic no avisa y cerrar.
  - Puntero: pendientes-copia-de-agent-hz498.md → «Copia de agent-hz498: falso aviso de tamaño y retención que no borra».

## 5. Copia de seguridad automática de la documentación de Drive (puesto de Carlos, 21-dic, qn11)
- Problema: toda la documentación de Z4 vive solo en Google Drive; si se pierde o se borra, no hay otra copia que conozcamos.
- Objetivo: copia automática, cifrada y fuera de esa cuenta, que se pueda restaurar y avise si falla.
- Puntero: pendientes-copia-de-seguridad-automatica-de-la.md → «Copia de seguridad automática de la documentación de Drive».

## 5 bis. Zecretario y Asana (Carlos, 21-dic: «Ponlo por las de arriba, creo que es prioritario»; puesto elegido por mí; Carlos, 27-dic: «Me da igual, eso ponlo donde tu veas»)
- Problema: Carlos tiene una lista interminable de tareas en Asana, de empresa y personales, y ningún agente trabaja para él. Retomado el 27-dic en su chat.
- Objetivo: decidir cómo se implementa Zecretario, su asistente privado, que solo propone, y que le ayude ya a organizar Asana (Carlos, 27-dic).
- Puntero: pendientes-zecretario-asana-y-vision-global-de-los.md → «Zecretario, Asana y visión global de los agentes».

## Con fecha (lo llevan sus sesiones; puestos confirmados por Carlos el 20-dic)
### 6. Alavela, subsanación para red.es: ENTREGADA el 21-dic (Nuria, 28-dic, tema 1454); espera a red.es
- Problema: red.es pide el Excel de accesibilidad con resultados reales. El Excel está terminado y Nuria lo sabe (lunes 21-dic, 13:51, mensaje 954).
- Objetivo: que Nuria lo entregue como tarde el martes 22 y lo confirme.
- La lleva `tg-alavelayachting-accesibilidad-20261217-1803`. Puntero: pendientes-alavelayachting-com.md → «alavelayachting.com: subsanación de accesibilidad para red.es».

### 7. Cuentas de Aida y Nuria: la fecha tope es el 24-dic
- Problema: siguen con el SMS como segundo paso, y ahora sus cuentas dan órdenes a Claude.
- Objetivo: passkeys y verificación en dos pasos de Telegram.
- Puntero: pendientes-maximo-de-tareas-tg-y-seguridad-de-las.md → «Máximo de tareas `tg-*` y seguridad de las cuentas del equipo» (tema [id: 743]).

### 7 bis. SiteGround: pasar las webs del Cloud 2 al 1 y cancelar el 2, antes del cobro del 23-ene-2027 (punto añadido el 29-dic al partir pendientes; puesto elegido por Claude)
- Problema: el Cloud 2 cuesta 112 €/mes + IVA por unas pocas webs; se cobra el 23-ene.
- Objetivo: mover las que se quedan al Cloud 1 y cancelar el 2 antes de esa fecha (lo lleva el chat «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34»; `.claude/tarea-siteground-cloud2.md`).
- Puntero: pendientes-siteground-cloud-2-al-1.md → «SiteGround: pasar las webs del Cloud 2 al 1 y cancelar el 2…».

### 7 ter. Protocolo de migraciones que se entienda y se siga (Carlos, 29-dic; puesto elegido por Claude: junto a la migración que lo estrena)
- Problema: el documento Migraciones web mezcla épocas y métodos que se contradicen, y cada migración se hace a medias entre él, notas sueltas y la skill.
- Objetivo: un protocolo claro, con un camino por tipo de migración, enlazado desde el Índice General, y que el corte de equipate77 sea su primer uso.
- Puntero: pendientes-protocolo-de-migraciones.md → «Protocolo de migraciones que se entienda y se siga»; `.claude/tarea-protocolo-migraciones.md`.

## 8. Acceso de Claude a todas las webs (subido por Carlos el 20-dic, qn4 y qn5)
Por qué juntos: Z4 Servers es la lista de webs que hay que recorrer.
- **Acceso de Claude a todas las webs** (prioridad de Carlos del 14-dic; sin leer entero, 86 KB).
  - Problema: Claude aún no entra en todas las webs; las tandas de SiteGround están a medias (18 webs con CA, PR por mirar, 6 webs sin copia en Drive) y la CA de la YubiKey no se usa todavía con `z4-firma`.
  - Objetivo: terminar las tandas para poder mantener y diagnosticar cualquier web sin depender de Carlos.
  - Puntero: pendientes-acceso-de-claude-a-todos-los-servidores-y.md → «Acceso de Claude a todos los servidores y documentación» → «14-dic (23:55) — SiteGround por colaborador» → entrada del 17-dic, «Siguiente».
- **Z4 Servers como fuente de la verdad: paso 5** (sin leer entero, 38 KB).
  - Problema: la hoja no tiene todavía todas las webs y servidores al día.
  - Objetivo: terminar el paso 5 para que Z4 Servers sea la única lista fiable.
  - Puntero: pendientes-z4-servers-como-fuente-de-la-verdad-de-webs-y.md → «Z4 Servers como fuente de la verdad…» → «Siguiente paso exacto (18-dic)».

- **CERRADA (23-dic-2026): caída del Cloud 1 de SiteGround del 21-dic y bot de doncopion.es.** Freno instalado dentro de la web y probado. Lo de fondo sigue en los dos «Migrar…» de abajo.
  - Problema: Corner Salud (VIP) y al menos otras 8 webs cayeron 28 minutos por falta de CPU y memoria justo al llegar un bot a doncopion.es, que pasó por Cloudflare y Sucuri; puede repetirse.
  - Objetivo: que un cliente compre bien en doncopion.es y que Sucuri o Cloudflare paren estos bots sin estorbarle.
  - Puntero: pendientes-caida-del-cloud-1-de-siteground-del-21-dic.md → «Caída del Cloud 1 de SiteGround del 21-dic (16:56-17:24)…».
- **Caída del Cloud 1 de SiteGround del 24-dic (01:55-02:36)** (tarea cerrada el 24-dic) (punto añadido el 29-dic al partir pendientes; puesto elegido por Claude).
  - Problema: segunda caída de Corner Salud (VIP) y todo el Cloud 1 en tres días, sin memoria; causa probable, un pico de bots en artesaniaarabar.es.
  - Objetivo: lo que queda del bloque (respuesta de SiteGround, ya leída el 27-dic; freno de carga instalado el 27-dic en artesaniaarabar.es; la versión 1.1, preparada, espera OK de Carlos).
  - Puntero: pendientes-caida-del-cloud-1-de-siteground-del-24-dic.md → «Caída del Cloud 1 de SiteGround del 24-dic (01:55-02:36)…» → «Lo que queda».
- **Caída del Cloud 1 de SiteGround del 26-dic (22:09-22:24)** (tarea y tema, cerrándose desde el 30-dic; sigue aquí) (punto añadido el 29-dic al partir pendientes; puesto elegido por Claude).
  - Problema: tercera caída en seis días, 15 min con PHP colgado, causa sin saber; solo mirada desde fuera.
  - Objetivo: leer los registros de la franja de la caída (espera firma de Carlos) y dar fecha a «Migrar Corner Salud».
  - Puntero: pendientes-caida-del-cloud-1-de-siteground-del-26-dic.md → «Caída del Cloud 1 de SiteGround del 26-dic (22:09-22:24)…» → «Esperando a Carlos».
- **Freno a los escáneres en z4studios.com** (queda de la caída del 28-dic; causa confirmada y documentada el 31-dic; puesto elegido por Claude; tema [id: 1471]).
  - Problema: el 28-dic un escáner pidió 1.971 ficheros en 5 minutos y dejó la web (VIP) sin responder unos 9; no se llevó nada, pero puede repetirse.
  - Objetivo: que una sola IP no pueda ocupar todo PHP: límite de peticiones por IP (en nginx o en Cloudflare). Carlos, 31-dic: tarea apuntada y aviso por Telegram el 3-ene-2027 (10:05) para abrir su chat.
  - Puntero: pendientes-caida-de-z4studios-com-del-28-dic.md → «Caída de z4studios.com del 28-dic (16:43-16:52)…».
- **Llevar un cambio de z4stack a todos los servidores: lista de versiones y script** (OK de Carlos, 22-dic, 18:20: por delante de las dos migraciones de abajo; estructural).
  - Problema: cada cambio de z4stack hay que repetirlo a mano en cada servidor; por eso en 2023 se dejó de usar para muchas webs.
  - Objetivo: llevar un cambio probado a todos los servidores con comprobación y vuelta atrás, estrenándolo con la subida de nginx.
  - Puntero: pendientes-llevar-un-cambio-de-z4stack-a-todos-los.md → «Llevar un cambio de z4stack a todos los servidores…».
- **Migrar Corner Salud fuera del Cloud 1 de SiteGround** (Carlos, 22-dic, 14:11; estructural; puesto confirmado por Carlos el 22-dic, 14:16, en URGENCIAS).
  - Problema: Corner Salud (VIP) comparte CPU con doncopion.es, que ya ha tumbado el Cloud entero dos veces; bloquear cada bot es un parche.
  - Objetivo: un destino donde ninguna otra web la pueda tumbar, y mudarla sin perder leads, mejor después de IAP. Destino decidido por Carlos el 31-dic, 15:13: el VPS-2 de OVH ya comprado, `pr-cornersalud-hz514` (en alta).
  - Puntero: pendientes-migrar-corner-salud.md → «Migrar Corner Salud (VIP) fuera del Cloud 1 de SiteGround…».
- **Migrar doncopion.es fuera del Cloud 1 de SiteGround, a z4stack** (Carlos, 22-dic, 18:03: «sacamos las dos, pero sin prisa»; estructural; el puesto lo he elegido yo, junto a Corner Salud).
  - Problema: su tráfico de bots ya ha tumbado dos veces el Cloud donde están otras 20 webs, y allí no controlamos el filtro de Sucuri.
  - Objetivo: servidor propio con z4stack, sin perder pedidos en el cambio, después de IAP.
  - Puntero: pendientes-migrar-doncopion-es-fuera-del-cloud-1-de.md → «Migrar doncopion.es fuera del Cloud 1 de SiteGround…».

## 9. Agentes nuevos
Por qué juntos: el mismo patrón (skill ligada a un protocolo de Drive y accesos en solo lectura). Primero SEO y SEM (Carlos, 20-dic, 14:4x: «puesto 8 o 10»; «OK, como lo has puesto»), después el contable (Carlos: «puesto 10-15»).
- **Skill de SEO para Zerebro** (la de SEM, hecha el 22-dic: `z4-sem`).
  - Problema: en breve habrá tareas de SEO, y Zerebro no tiene skill ni acceso a Semrush; Search Console, solo el de IAP.
  - Objetivo: una skill ligada a los protocolos de Drive, sin agente nuevo. Empieza por leer Protocolo SEO y SEO, que ya abren.
  - Puntero: pendientes-skills-de-seo-y-sem-para-zerebro.md → «Skills de SEO y SEM para Zerebro».
- **Agente contable: facturación mensual, Holded, Airtable y gestoría** (estructural; decide Carlos).
  - Problema: la gestoría cuesta mucho y la facturación mensual se hace a mano.
  - Objetivo: un agente aparte, con identidad propia, que prepare el trabajo, y que la gestoría quede para revisar y firmar, por horas o más barata. Empieza por saber qué hace hoy la gestoría y cuánto cuesta.
  - Puntero: pendientes-agente-contable.md → «Agente contable: facturación mensual, Holded, Airtable y gestoría».
- **Zeguridad** (Carlos, 21-dic: tarea aparte, cuando Zecretario funcione, Zerebro haga SEO y SEM y haya agente contable).
  - Problema: nadie vigila a los agentes en conjunto, y cada uno nuevo suma riesgo.
  - Objetivo: cubrirlo con scripts y vigías (permisos, registros y corte de acceso), no con otro agente permanente.
  - Puntero: pendientes-zeguridad.md → «Zeguridad: funciones de seguridad de los agentes».
- **Zerebro autónomo: gerente de pendientes, y Zeguridad como condición** (Carlos, 31-dic-2026, 18:0x; puesto elegido por Claude: junto a Zeguridad; es la tarea de su chat).
  - Problema: Carlos es el embudo: cada paso espera su OK y se avanza despacio.
  - Objetivo: que Zerebro haga solo los pendientes que pueda (webs no VIP, mantenimiento, vulnerabilidades, documentación), molestándole solo para firmas y tokens, con Zeguridad vigilándolo desde un servidor propio y una copia que Zerebro no pueda tocar.
  - Puntero: pendientes-zerebro-autonomo.md → «Zerebro autónomo: gerente de pendientes, y Zeguridad como condición»; `.claude/tarea-zerebro-autonomo.md`.
  - Subtarea nueva (Carlos, 1-ene-2027, «3. a»): Zeguridad temporal como usuario aparte en agent-hz498, empezando por un script de root que copie los chats donde `agent` no pueda tocarlos. Puntero: pendientes-zeguridad.md, línea del 1-ene-2027, 22:51. [Protocolo en Drive](https://docs.google.com/document/d/1K7CBZT_-ire50CqTMLM7tvEtByaSpBAkN3sPNnhQDG0/edit).

## 10. Vigías y Zentralita
Por qué juntos: los mismos scripts y una sola instalación con `z4-tg-instalar`.
- **Zentralita deja de pasar mensajes mientras espera un permiso** (añadido el 23-dic, 17:2x; primero del grupo por OK de Carlos, 23-dic, qn7 punto 4; es de la familia de «Avisos que se pierden en Zentralita»).
  - Problema: el 23-dic, de 17:03 a 17:16, un permiso pendiente la dejó parada y 6 mensajes del tema de Muriblat no llegaron a la tarea; en una caída VIP sería grave.
  - Objetivo: que un bloqueo de Zentralita no deje mensajes sin entregar, o que se note enseguida (en otra sesión, Carlos 23-dic).
  - Puntero: pendientes-zentralita-deja-de-pasar-mensajes-a-las.md → «Zentralita deja de pasar mensajes a las tareas mientras espera un permiso».
  - **Decidido (Carlos, 30-dic-2026, 16:11; chat «Zentralita permisos · c8d89479»):** la causa principal está quitada (Zentralita en modo `dontAsk`, instalado y probado). El reparto sin pasar por ella, opción C: no se hace; «si pasa a menudo o es un problema, ya te lo diremos». Queda solo mirar su arranque automático en el próximo reinicio de agent-hz498.
- **Avisos de Solid: montar el vigía** (seguridad de webs VIP).
  - Problema: Solid avisa de plugins vulnerables a tech@, y nadie los mira. Desde el 20-dic, 04:15, los correos entrantes a tech@ ya llegan a z4agente@: Carlos creó la regla en «Routing»; antes solo estaba en «Compliance», que copiaba los salientes. Lo comprobé con su correo «test 2». Desde entonces llegan avisos reales a z4agente@ (comprobado el 20-dic, 20:0x: resúmenes diarios de cornersalud.com, que es VIP, equipate77 y somoslievre, y escaneos de issapsicologia). Pero nadie los lee todavía.
  - Objetivo: montar el vigía `z4-solid-vigia`, que ya tiene OK. Avisa por Telegram de las vulnerabilidades nuevas y pide OK para parchear.
  - Puntero: pendientes-avisos-de-solid-security-telegram-parches-con.md → «Avisos de Solid Security…» → «Diseño acordado (11-dic)» y «Siguiente paso».
  - Hecho (30-dic-2026, 04:06): vigía instalado y funcionando (línea «Vigía de avisos de Solid Security» de `estado.md`). Corner Salud, parcheada a las 14:34, y regla de mantenimientos, decidida y escrita (30-dic). Queda: PR (Essential Addons, con Carlos presente, «cuando pueda») y los fallos graves sin 🔴 de Corner Salud antes del 6-ene (`.claude/tarea-solid-avisos-parches.md`).
- **Avisos que se pierden en Zentralita.**
  - Problema: `z4-tarea` dio por entregados avisos que no llegaron (ANKA, 18-dic: Nuria esperó 4 h) y el vigía no abrió la tarea de la caída de IAP del 18-dic.
  - Objetivo: averiguar por qué y arreglarlo.
  - Puntero: pendientes → «Desde Telegram» (segundo bloque), 18-dic 13:12 y 14:37.
- **Monitores de Site24x7 que faltan por clasificar.**
  - Problema: Windows Foros, Tizen Foros y Club Agencias no tienen monitor de caída, y falta decidir si lo necesitan Z4 Cubicaje, xthelastuniverse.com y Beagle.
  - Objetivo: que Nuria cree los tres y decida los otros (pedido el 21-dic, 09:08, tema [id: 945]; espera su respuesta) y comprobar con la API que el vigía los ve.
  - Puntero: pendientes → «Desde Telegram» (segundo bloque), 18-dic 12:40 y siguientes, y 20-dic 02:55.
- **Vigía de caídas: documentar el cambio de soporte@.**
  - Objetivo: proponer dónde se documenta el cambio del vigía de soporte@.
  - Puntero: pendientes-vigia-de-webs-caidas-con-site24x7.md → «Vigía de webs caídas con Site24x7».
- **Vigía de menús de las `tg-*`.**
  - Objetivo: resuelto el 21-dic (diálogo apagado, título corregido y mención a Carlos); solo queda ver que no vuelve a salir.
  - Puntero: pendientes-sesiones-tg-paradas-en-un-menu-de-claude-code.md → «Sesiones tg-* paradas en un menú…».
- **Comprobación automática de las reglas de Zentralita** (estructural; decide Carlos).
  - Problema: antes de instalarla no veo su CLAUDE.md vivo, y un `cmp` me engañó el 18-dic.
  - Objetivo: un script de solo lectura que lo compare, a cambio de abrir una puerta de lectura entre los dos usuarios.
  - Puntero: pendientes-zentralita-comprobar-reglas-antes-de-instalar.md → «Zentralita: comprobación automática de sus reglas…».
- **`z4-caida-comprobar` da un falso «antibots» cuando el servidor solo está lento** (añadido el 20-dic, 21:1x; puesto confirmado por Carlos el 21-dic).
  - Problema: en la caída de engineerproyectosenergeticos.com dijo «antibots, no una caída» con PHP colgado 60 s, y salió un error de `mv`. El veredicto final sí fue bien.
  - Objetivo: que la repetición con el UA de curl solo cuente si responde dentro del límite del monitor, y arreglar el `mv`.
  - Puntero: pendientes-caida-de-engineerproyectosenergeticos-com-del.md → «Caída de engineerproyectosenergeticos.com del 20-dic…».
- **`z4-caida-comprobar --esperar`** (añadido el 20-dic, 22:5x; al final del grupo 9: Carlos, 20-dic, «donde quieras, decide tú»).
  - Problema: en la caída de IAP de las 22:14 un bucle improvisado no vio la vuelta (302) y el aviso salió 14 min tarde.
  - Objetivo: un modo que repita la comprobación completa hasta «FUNCIONA» y avise.
  - Puntero: pendientes-z4-caida-comprobar-esperar.md → «`z4-caida-comprobar --esperar`…».
- **Vigía de OVH Email Pro: cerrar la prueba y los flecos** (añadido el 21-dic al final del grupo; lo lleva «Emails de incidentes OVH · 80ae6a12»).
  - Problema: los formularios de IAP, Corner Salud, Holaducha, Reformado Hogar y Z4 salen por OVH Email Pro; si falla, se pierden leads. El vigía ya está instalado, pero falta probarlo de verdad con Telegram.
  - Objetivo: cerrar esa prueba y que Carlos decida la regla para Zentralita y el latido en Site24x7.
  - Puntero: pendientes → «Vigía de OVH Email Pro: cerrar la prueba y los flecos».
- **Vigía de caídas: ¿cuándo vuelven los tres niveles?** (punto añadido el 29-dic al partir pendientes; puesto elegido por Claude).
  - Problema: desde el 20-dic, «de momento», a URGENCIAS solo llegan las VIP y el resto avisa con 15 min de umbral.
  - Objetivo: revisar con Carlos cuándo vuelven los tres niveles.
  - Puntero: pendientes-vigia-de-caidas.md → «Vigía de caídas: de momento, solo las VIP en URGENCIAS» → «Abierto».
- **Zentralita: corrección de artesaniaarabar.es en su lista de webs** (punto añadido el 29-dic al partir pendientes; puesto elegido por Claude).
  - Problema: `webs-z4.txt` tenía el dominio mal escrito y le pedía permiso para abrir la web buena.
  - Objetivo: instalado con el commit 6e48e52 (Carlos, 29-dic, 20:00; la lista corregida está en la copia instalada); falta comprobar que su `settings.json` lleva `WebFetch(domain:artesaniaarabar.es)` y cerrar el bloque.
  - Puntero: pendientes-zentralita-artesaniaarabar.md → «Zentralita: instalar la corrección de artesaniaarabar.es…».

## 11. nginx en todos los servidores
Por qué juntos: el mismo cambio, servidor a servidor. Lo de PR puede ir en «PR con Carlos delante».
- **nginx 1.21.6 en z4studios.com.**
  - Problema: tiene fallos que DigitalOcean califica de críticos (CVSS 9.2). PR está sin mirar.
  - Objetivo: subir a 1.30.9 en una ventana que fije Carlos.
  - Puntero: pendientes-migracion-de-iap-a-iap-hz512.md → «Migración de IAP a iap-hz512» (punto de nginx).
- **Fallo de nginx que deja descargar copias y logs.**
  - Problema: nginx no lee `.htaccess`, así que las copias y los logs dentro de la web se pueden descargar desde fuera. Solo está arreglado en z4studios-com-hz455 y staging-hz499.
  - Objetivo: llevar el snippet a iap-hz512, PR y los droplets de DigitalOcean (Dolibarr incluido).
  - Puntero: pendientes-limpieza-y-rotacion-de-copias-en-drive-unidad.md → «Limpieza y rotación de copias en Drive…» (tandas del snippet).

## 12. Accesos y credenciales
Por qué juntos: el mismo trabajo (averiguar dónde se usa cada cosa, rotar o cerrar y probar).
- **Gestor de contraseñas para Z4** (el primero de esta tarea: Carlos, 21-dic, qn11).
  - Problema: las credenciales de los clientes están en hojas de Google, y Claude ya forma parte del equipo; el 6-dic-2025 se descartaron los gestores por engorrosos.
  - Objetivo: replantearlo: solo se cambia si el equipo trabaja igual de rápido que ahora y además mejora la seguridad.
  - Puntero: pendientes-gestor-de-contrasenas-para-z4.md → «Gestor de contraseñas para Z4: decidir si se usa y cuál».
- **staging-hz499: 25 ficheros con secretos legibles por otros y el uid 1002 huérfano.**
  - Problema: cualquier usuario del servidor puede leer 25 ficheros con secretos, entre ellos una llave SFTP de resources-hz458. Además, la carpeta de scripts que ejecuta root es de un uid sin dueño (1002), y lo heredaría cualquier usuario nuevo.
  - Objetivo: quitar el permiso de lectura (Carlos dio el OK el 8-dic).
  - Puntero: pendientes-plan-y-decisiones-del-alta.md → «Plan y decisiones del alta» («uid 1002 huérfano en staging») y `staging-hz499/.claude/pendientes.md` (línea de «Seguridad»).
- **Restos de Maka y de 2019.**
  - Problema: llave del git y palabras de Akeeba; una llave SFTP dentro del repo; un token de GitHub en claro en z4studios-com-hz455.
  - Objetivo: rotar y limpiar, con plan de dónde se usa cada cosa.
  - Puntero: pendientes-credenciales-de-z4stack-que-han-estado-a-la.md → «Credenciales de z4stack que han estado a la vista»; `z4studios-com-hz455/.claude/pendientes.md` → «21. Token de GitHub» (el filtro de Cloudflare a PR, en «PR con Carlos delante»).
- **VPN o restringir por IP + proxy: firewall de SSH con lista de IPs** (desaparcada por Carlos, 21-dic, qn12; se hace después de «Continuidad de agent-hz498»).
  - Problema: el SSH de los servidores está abierto a cualquier IP.
  - Objetivo: decidir el método (propuesto: solo entran agent-hz498 y el servidor de reserva, y Carlos pasa a través de ellos) y aplicarlo servidor a servidor.
  - Puntero: pendientes-firewall-de-ssh-con-lista-de-ips.md → «Firewall de SSH con lista de IPs (en vez de VPN)…».
- **resources-hz458: SSH de 2016 abierto a internet.**
  - Problema: un SSH antiguo escucha abierto a todo internet en un servidor de producción. Es el servidor git de Z4 y está en uso (corregido el 31-dic: aquí ponía «una puerta de entrada que no hace falta»).
  - Objetivo: limitarlo por IP sin cortar el git y poner un SSH actual. No se cierra sin plan. Va con el firewall (punto anterior).
  - Puntero: pendientes-firewall-de-ssh-con-lista-de-ips.md → «Firewall de SSH con lista de IPs».
- **SSH: servidores antiguos y plan de llaves** (punto del 31-dic; puesto elegido por Claude: junto al firewall, que es su primera medida).
  - Problema: NIST desaconseja desde el 30-dic el tipo de nuestras llaves y CA, y hay tres servidores antiguos por los que no se pasan contraseñas ni copias.
  - Objetivo: plan de llaves en el primer semestre de 2027 (aviso por Telegram el 1-mar) y probar que la copia de Dolibarr se restaura.
  - Puntero: pendientes-ssh-poscuantico.md → «SSH: aviso poscuántico, servidores antiguos y plan de llaves».
- **hypervisor-001-hz447 y servidores que sobran** (Carlos, 31-dic; puesto elegido por Claude: junto a SSH, porque z4studios-com-hz460 tiene un fallo de SSH expuesto).
  - Problema: pagamos unos 91 €/mes por un servidor con Proxmox sin soporte, varias máquinas sin uso encendidas y la web antigua de Z4 con un SSH vulnerable.
  - Objetivo: apagar lo que no se usa, llevar lo que sí a su propio VPS y dar de baja el dedicado. OK de Carlos (31-dic) al alta de Claude y a sacar de ahí iosxtreme.com y smarttvnoticias.com con vía libre (`tarea-migracion-iosxtreme-smarttvnoticias.md`; el 31-dic, 15:1x, propuesto hacerlas estáticas en vez de comprar dos VPS).
  - Puntero: pendientes-hz447-y-servidores-que-sobran.md → «hypervisor-001-hz447 y servidores que sobran».
- **Pendientes técnicos del relevo del 7-dic.**
  - Problema: quedan sin proponer mejoras de acceso: el `mask` de journald en `z4-auditd.sh`, los temporizadores fallidos de `z4-root-sesion`, docker como root y las claves de foros a resources (caducan el 31-dic) y a hz455.
  - Objetivo: proponérselas a Carlos y hacerlas.
  - Puntero: pendientes-proxima-sesion-relevo-7-dic.md → «Próxima sesión (relevo del 7-dic-2026, noche)».
- **resources-hz458: clave vieja y sugerencias por aceptar.**
  - Problema: la clave `resources_ed25519` ya no hace falta; hay sugerencias del 1-dic sin aceptar en el documento del servidor.
  - Objetivo: dejar caducar o quitar la clave (caduca el 31-dic) y recordarle a Carlos las sugerencias.
  - Puntero: `resources-hz458/.claude/pendientes.md`.
- **Llaves SSH de hosting expuestas por el panel de SiteGround de Holaducha** (aparcado: Carlos, «no es prioritario»; la última de esta tarea).
  - Problema: desde el panel se podían descargar las llaves privadas de varias personas, que se usan en varias webs.
  - Objetivo: listar las llaves expuestas, ver dónde se usan y rotarlas.
  - Puntero: pendientes-incidente-llaves-ssh-holaducha.md → «Incidente: llaves SSH de hosting expuestas…».

## 13. Webs a retirar o simplificar
Por qué juntos: el mismo método, una web detrás de otra (Carlos, 20-dic: «varias webs que hay que pasar a estáticas… se hacen a la vez de forma consecutiva»).
- **diazaparicio.com a estática.**
  - Problema: sigue hackeada y en pausa por decisión de Carlos; su lectura `agent-diazaparicio` caduca el 11-ene.
  - Objetivo: pasarla a estática y hacer la limpieza posterior.
  - Puntero: `pr-diazaparicio-hz441/.claude/pendientes.md`.
- **gestionarroba.com da 526 desde el 13-dic.**
  - Problema: el certificado del origen ha caducado.
  - Objetivo: pasarla a estática (Carlos: «ya lo haremos»; hasta entonces se queda caída: «no es importante»).
  - Puntero: pendientes → «Desde Telegram», 16-dic.
- **elcorreodelorinoco.com a estática** (Carlos, 31-dic-2026: «podríamos hasta hacerla estática»; puesto por confirmar con Carlos).
  - Problema: no publica desde 2019 y vive en un servidor entero que se llena de disco.
  - Objetivo: pasarla a estática. No se puede mover de IONOS sin preguntar a Carlos (temas legales).
  - Puntero: fichas/.claude/elcorreodelorinoco.com.md.
- **profesionalesfarmaceuticos.com a estática** (añadida el 30-dic; puesto por confirmar con Carlos).
  - Problema: «Esa web no se usa» (Carlos, 30-dic), pero sigue siendo un WordPress que hay que mantener, y su formulario falla al enviar (90 veces desde mayo; no se arregla).
  - Objetivo: pasarla a estática («podríamos incluso añadirla a la lista de webs estáticas»). Antes, preguntar a quién iban los mensajes del formulario y quitarlo.
  - Puntero: `.claude/tarea-solid-avisos-parches.md`. SiteGround, `pr-profesionalesfarmaceuticos-hz433`.
- **Blog El Cerebro de Aparicio.**
  - Problema: un Joomla con PHP 5.6 en un servidor propio solo para él. Se cayó el 19-20 dic y vuelve a funcionar desde el 20-dic.
  - Objetivo: pasar lo importante al WordPress y eliminar pr-blogelcerebrodeaparicio-hz438.
  - Puntero: pendientes-blog-el-cerebro-de-aparicio.md → «Blog El Cerebro de Aparicio…».
- **ANKA: eliminar el hosting el 4-ene** (con fecha; lo lleva su sesión).
  - Problema: el cliente acabó el 17-dic. La web está apagada y con copia en Drive, pero el hosting sigue existiendo.
  - Objetivo: eliminarlo el 4-ene, la fecha que eligió Nuria, con el OK final de Carlos, como dice la norma aprobada (Carlos retiró la duda el 20-dic: «olvídalo»).
  - La lleva `tg-anka-baja-hosting-20261217-1150`. Aviso programado para el 4-ene, 09:30 (`z4-aviso-programado`, `anka-20270104`). Puntero: pendientes-baja-del-hosting-de-anka.md → «Baja del hosting de ANKA».

## 14. Otros
- Landing de Agentes IA duplicada para Aida.
- Lucas tiene que confirmar lo de clubagencias (pendientes-captcha-y-documento-de-clubagencias.md → «Captcha y documento de clubagencias»).
- **Protocolo del correo gratis de los clientes de web** (añadido el 23-dic al final del grupo; puesto por confirmar con Carlos; lo lleva tg-z4-protocolo-correo-clientes-20261223-1648). Problema: la documentación se contradice y Nuria lo necesita ya. Objetivo: un protocolo claro y una skill. → pendientes-protocolo-del-correo-corporativo-gratis-de.md → «Protocolo del correo corporativo gratis de los clientes de web…».

## 15. Listas de cada servidor
Por qué juntos: cada servidor tiene su lista y su orden; una sesión por servidor.
- **foros-hz470.** **No son prioridad: no molestar a Carlos con ellos** (29-dic-2026: «los foros me importan poco, no son prioridad y si me molestas con ellos cuando hay otras tareas prioritarias perdemos tiempo y foco de el objetivo de Z4 que es ganar dinero»; chat «Cerebro de Zerebro - Medir tareas sin documentar en Drive · 2e095d6f»). Sus dudas y pendientes se quedan en su fichero y no van en «Qué necesito de ti» de otras tareas; se tratan cuando Carlos pregunte por ellos.
  - Problema: tiene pendientes con un orden acordado con Carlos el 1-dic: 21 (administradores dormidos y menores), después 10, 11, 17 y 18, y luego 12.
  - Objetivo: seguir ese orden.
  - Puntero: `foros-hz470/.claude/pendientes.md`.
- **staging-hz499: generales y `z4-evidencias.sh`.**
  - Problema: quedan la alerta de disco y la limpieza de iosxtreme-hz472, Proxmox 7.2 sin soporte en hz447 y los cambios de `z4-evidencias.sh` aprobados el 23-nov.
  - Objetivo: hacerlos cuando haya acceso o hueco.
  - Puntero: `staging-hz499/.claude/pendientes.md` → «Generales» y «`z4-evidencias.sh` y `z4-drive.sh`».
- **z4studios.com: campaña de Google Ads y rol de los clientes.**
  - Problema: la campaña de /agentes-ia/ está sin montar; falta que Nuria confirme el rol de los clientes nuevos del área privada.
  - Objetivo: montar la campaña con el agente que decidan Carlos y Claudina, y cerrar lo del rol.
  - Puntero: `z4studios-com-hz455/.claude/pendientes.md` → «23» y «24».

## 16. Mantenimiento del Cerebro de Zerebro
Por qué juntos: todo son ficheros de `~/work` y `claude-config`.
- **Partir `pendientes.md` en un fichero por tarea y un índice corto** (Carlos, 29-dic: «A ahora»; primero del grupo, puesto elegido por Claude).
  - Problema: es a la vez lista e historial (687.000 caracteres, 83 bloques) y cuesta leerlo y encontrar lo abierto.
  - Objetivo: que cada chat lea solo su tarea. Después, Asana solo para lo que espera a una persona, con cuenta propia de Claude que no vea lo de Carlos.
  - Puntero: pendientes-revision-frente-a-anthropic-y-profesionales.md → «Revisión: cómo trabajamos frente a lo que recomiendan Anthropic y los profesionales»; en marcha (OK de Carlos, 29-dic; `prioridades.md` será el único índice): `.claude/tarea-partir-pendientes.md`.
- **Forma de trabajar: cerrar la tarea.**
  - Problema: está toda hecha y documentada, pero falta ver en real que las compactaciones automáticas funcionan (chats a 367k, `tg-*` a 400k, chats parados) y que un chat sin fichero de tarea lo crea al compactarse (hook cambiado el 23-dic).
  - Objetivo: medirlo hacia el 2-ene-2027 y cerrar la tarea.
  - Puntero: `.claude/tarea-forma-de-trabajar.md` y pendientes-nueva-forma-de-trabajar.md → «Nueva forma de trabajar…».
- **Subir al respaldo lo que solo está en hz498.**
  - Problema: `sg_tanda.py`, `updraft.sh` y el commit 2f2d348 (horas en `z4_trozos.py`) no tienen copia en GitHub.
  - Objetivo: subirlos (desde el 19-dic, sin esperar OK).
  - Puntero: pendientes-cada-sesion-sube-solo-lo-suyo-a-claude-config.md → «Cada sesión sube solo lo suyo a `claude-config`».
- **Preguntas sueltas de sesiones archivadas.**
  - Problema: no se sabe si se hizo el rol en la carpeta de diazaparicio.com de Drive (el cherry-pick a PR, en «PR con Carlos delante»).
  - Objetivo: comprobarlo y cerrarla o convertirla en tarea.
  - Puntero: pendientes-preguntas-sueltas-de-sesiones-archivadas.md → «Preguntas sueltas de sesiones archivadas».
- **Reglas de la memoria con OK: ¿qué tal la prueba?** (de «Permisos de escritura», cerrado).
  - Objetivo: hacia el 23-dic, preguntar a Carlos qué tal va (en prueba «unos días» desde el 20-dic).
  - Puntero: pendientes-permisos-de-escritura.md → «Permisos de escritura…» → «Queda», punto (3).
- **Filosofía de Z4 frente a Cultura de empresa.**
  - Objetivo: cuando Carlos acepte las sugerencias, dejar el documento Filosofía solo con el enlace.
  - Puntero: pendientes-filosofia-de-z4-frente-a-cultura-de-empresa.md → «Filosofía de Z4 frente a Cultura de empresa».
- **Reducir el consumo de Claude** (20-dic; puesto confirmado por Carlos el 21-dic).
  - Problema: 1.058 $ a precio de API en 7 días y el límite semanal en aviso.
  - Objetivo: que Carlos decida qué medidas se aplican (de la A a la F; a Carlos le gusta la A) y documentarlo en el Historial de agentes de IA.
  - Puntero: pendientes-reducir-el-consumo-de-claude.md → «Reducir el consumo de Claude: decidir qué medidas se aplican».
- **Repetir el 10-ene-2027 la medida de cuántas tareas acaban sin documentar en Drive** (la primera, hecha el 27-dic; aviso programado; OK de Carlos el 27 y el 28-dic; queda de «Todo pasa por protocolos», cerrado el 27-dic, 21:29; puesto elegido por Claude: antes del recorte del global, que depende de este dato).
  - Problema: solo las webs en las que Claude entra por SSH tienen un control automático que obligue a documentar; en lo demás depende de que se acuerde, y no se sabe cuánto falla.
  - Objetivo: la cifra de los últimos 14 días, para decidir si hace falta un hook de cierre general y una skill `z4-documentar`.
  - Puntero: pendientes-todo-pasa-por-protocolos-y-todo-queda.md → «Todo pasa por protocolos y todo queda registrado», última línea.
- **Propuesta de Nuria: si quien puso una regla pide saltársela, ¿manda su petición?** (añadido el 24-dic, 09:3x, al final del grupo; propuesto a Carlos en tg-muriblat-copia-blog-20261223-1636).
  - Problema: con Carlos y Aida de vacaciones, la regla 6 de `z4-respuestas-clientes` (OK de Aida o Carlos a cada correo) dejó parada la justificación de Muriblat, aunque Aida había pedido enviarla a primera hora.
  - Objetivo: que Carlos decida si la regla 6 cambia y cómo.
  - Puntero: pendientes-propuesta-de-nuria-para-carlos.md → «Propuesta de Nuria para Carlos: si quien puso una regla pide algo que la salta…».
- **Mejoras a partir de MCP y «code mode»** (27-dic; al final de su grupo; orden entre ellas, OK de Carlos el 27-dic, qn9).
  - Problema: el CLAUDE.md global crece sin freno y no hay pruebas que digan si las reglas se cumplen.
  - Objetivo: menos gasto y reglas que se cumplan solas, sin perder ninguna.
  - Orden: ~~1.º que `z4-gdocs-entrada.py` envíe él mismo a Google Docs~~ (cerrado el 29-dic: no se hace); 2.º pruebas del Cerebro de Zerebro; 3.º recorte del CLAUDE.md global; 4.º «regla de dos» antes de crear cada agente y skills y MCP de terceros solo revisados (Zeguridad).
  - Puntero: pendientes-mcp-y-code-mode.md → «MCP y «code mode»: mejoras propuestas, sin decidir (27-dic-2026)».

- ~~**Formato de las respuestas: documento propio y fuera del global**~~ (cerrado el 29-dic: hecho; adelanta parte del recorte del global).
  - Problema: el formato solo está en la sección J del global, que ya es demasiado largo, y no se puede pasar a otra IA.
  - Objetivo: un documento para compartir y la regla en un sitio que se aplique siempre sin alargar el global.
  - Puntero: pendientes-formato-de-las-respuestas.md → «Formato de las respuestas: documento para compartir con cualquier IA y sacarlo del global».


## 17. Agente comercial: que aprenda de nuestras respuestas y aconseje (Carlos, 20-dic: «posición baja»; no es urgente)
- Problema: Claude propone respuestas a clientes solo a veces y no aprende de lo que al final se envía.
- Objetivo: guardar cada propuesta junto al texto enviado y medir si se van pareciendo; cuando lo estén, probar con las primeras consultas de leads (chat o WhatsApp), con un agente aparte. Sigue enviando una persona.
- Puntero: pendientes-agente-comercial.md → «Agente comercial: aprende de nuestras respuestas y aconseja».

## 18. Ideas sin decidir
- Agentes IA por rol (pendientes-otros-agentes-ia-por-rol.md → «Más adelante: dar de alta otros agentes IA por rol»). Criterio aprobado «de momento» por Carlos el 20-dic (separar por público y sensibilidad, no por disciplina); SEO y SEM, el contable y el comercial tienen ya punto propio.
- Ver los ficheros del servidor desde la app (pendientes-ver-ficheros-del-servidor-desde-claude-ai.md → «Idea, sin decidir…»).
- Acceso de Claude a Airtable y Score (pendientes → «Desde Telegram», 10-dic).
- Avisos con tiempo de plazos e informes y un sitio oficial para los SEPA, ideas de Aida (pendientes → «Desde Telegram», 17-dic).

## 19. equipate77: venderla (web, stock y redes). La lleva Aida desde el 30-dic (Carlos: «que sea ella la responsable. QUiero vender ya»); el puesto es del 20-dic («puedes bajarlo a últimos puestos»)
- Problema: equipate77.com es una tienda propia de Z4 que nadie gestiona; tiene stock y solo da gastos. Las falsas caídas por el antibots de SiteGround ya están resueltas: `z4-caida-comprobar` arreglado e instalado el 20-dic a las 19:39, y el tema con SiteGround cerrado.
- Objetivo: venderla ya, entera o por partes. Aida reúne los datos que faltan (stock, redes, costes, interesados) y sigue el plan de [Equipate77 - Cómo venderla o sacarle partido](https://docs.google.com/document/d/1jIDHDIdz4_zJvjxr_ixGKCLamNmArP1ON1ax38yAmUc/edit). Encargo enviado el 30-dic, 13:57, en el tema «Equipate77 · correo info@ y datos para venderla [id: 933]»; Aida está de vacaciones hasta el 7-ene: empieza al volver (Carlos, 30-dic: «ya hablará Aida cuando pueda»).
- Puntero: pendientes-equipate77.md → «equipate77: web propia de Z4, portada en caché 22 días y origen con 520».

## Mejoras internas y aparcados
Cada uno con su puntero a pendientes. Se retoman cuando Carlos lo diga.
- **Auditoría de `z4-firma`** (Carlos: «ya te diré»). Problema: el script con el que firmas vive en el repo donde escribe Claude. Objetivo: que no pueda cambiar qué se firma y, además, poder firmar un acceso que empiece a una hora determinada (Carlos, 21-dic). → pendientes-auditoria-z4-firma.md → «IMPORTANTE: auditoría de `z4-firma`».
- **Documentos de agent-claudina por mover.** Problema: los documentos que crea Claude se quedan en su Mi unidad. Objetivo: avisarte al llegar a 10 y moverlos en lote (van 6). → pendientes-documentos-de-agent-claudina-por-mover-a-la.md → «Documentos de agent-claudina por mover a la unidad compartida».
- **Hook de encargos duplicados.** Lo instalas tú; ya está preparado. → pendientes-autorizar-a-claude-por-telegram-con-seguridad.md → «Autorizar a Claude por Telegram con seguridad» → «19-dic, 04:03-04:19».
- **Navegador para Claude.** Problema: el reCAPTCHA impide a Claude entrar en paneles. La VM la descartaste el 15-dic. → pendientes-navegador-para-claude.md → «Navegador para Claude».
- **Correo de clientes y prioridades con Claude.** El plan tiene tu OK y está sin montar. → pendientes-correo-de-clientes-y-prioridades-con-claude.md → «Correo de clientes y prioridades con Claude».
- **Plataforma de hosting para todas las webs.** Una web por máquina, con copias cada hora y recuperación. Nada contratado. → pendientes-plataforma-de-hosting-para-todas-las-webs.md → «Plataforma de hosting…».
- **Claude Code 2.1.352.** Revisar más a fondo lo que salió del vigía de versiones. → pendientes-claude-code-2-1-352.md → «Claude Code 2.1.352: revisar más a fondo…».
- **Acceso de Claude a GA4 y GTM de IAP.** → pendientes-acceso-de-claude-a-ga4-y-gtm-de-iap.md → «Acceso de Claude a GA4 y GTM de IAP».
- **Copia de cada web dada de baja, sin datos personales** (Carlos, 21-dic: «prioridad baja»). Problema: las copias de las bajas llevan datos personales y contraseñas, y solo hace falta nuestro trabajo. Objetivo: decidir qué se queda y qué se elimina, igual para todas; de momento, copia completa como siempre. → pendientes-copia-de-cada-web-dada-de-baja-sin-datos.md → «Copia de cada web dada de baja, sin datos personales».
- **Tareas de Telegram en pausa y tareas hermanas.** → pendientes-tareas-de-telegram-en-pausa-y-tareas-hermanas.md → «Tareas de Telegram en pausa y tareas hermanas».
- **Limpieza del Cerebro de Zerebro.** En pausa hasta el 29-dic; falta comprobar que el aviso del 21-dic llega al General. → pendientes-limpieza-del-cerebro-y-aviso-para-revisarlo.md → «Limpieza del cerebro y aviso para revisarlo».

## Salido de la lista
- Mapa de Z4 con Claude e imágenes públicas de la papelera de Drive (pendientes-mapa-z4-con-claude.md → «Mapa de Z4 con Claude: dibujo de cómo está todo conectado»): cerrado el 30-dic, 15:18, con OK de Carlos. Registro en Agentes IA, 30-dic.
- Metodología para colaboradores nuevos (staging, y a producción Maka o Carlos): cerrado el 27-dic, 20:57. Carlos la quería solo como idea interna; está en la guía «Cómo buscar, contratar y gestionar colaboradores» → «Fase de operativa diaria», como sugerencia.
- Vigía de soporte@, la respuesta de un proveedor sobre algo ya pasado salta como urgencia (bloque quitado, ya cerrado): instalado el 24-dic, 15:37, con OK de Carlos. Registro en Agentes IA, 24-dic.
- Token de Cloudflare de IAP con escritura (pendientes-token-de-cloudflare-de-iap-con-escritura.md → mismo título): sin nada por hacer; Carlos decidió el 23-dic que el permiso se queda. El bloque sigue porque guarda cómo usarlo.
- Respuesta a Claudia, la IA de Jacinto (pendientes-respuesta-a-claudia-la-ia-de-jacinto.md → «Respuesta a Claudia, la IA de Jacinto (Grupo Zamora / Viscodream)…»): cerrado el 24-dic, 04:19 (Carlos: «cierra»); correo enviado a las 04:14 con copia a `carlos@`.
- Id en el título de las sesiones (pendientes, bloque quitado con OK de Carlos, 22-dic): cerrado el 22-dic, 14:1x; Carlos lo ha visto en un chat nuevo de la app. Registro en Agentes IA, 19 y 22-dic.
- Lo que Carlos aprobó y no se hizo (los 4 de la revisión A; pendientes-autorizar-a-claude-por-telegram-con-seguridad.md → «Autorizar a Claude por Telegram con seguridad» → «20-dic, 20:1x-20:2x» y «20-dic, 20:2x»): cerrado el 20-dic, 20:2x, en el chat «Aprobado sin hacer · 626fd4a4». El snippet ya estaba en master; vigía de soporte@ instalado; binlogs de iap-hz512 a 7 días; sin llaves de Maka ni Yago en iap-hz512. Queda: el push de 493a4db y e039707 en iap-hz512 (bloque de IAP, punto 3).
- Caídas dadas por buenas mirando la portada cacheada (pendientes, bloque quitado): hecho el 20-dic, 15:2x; registro en Agentes IA («Caídas: nunca «funciona» sin comprobar sin caché»). Quitado con OK de Carlos (qn3).
- Sugerencias invisibles en Docs (pendientes-sugerencias-invisibles-en-google-docs-con.md → «Sugerencias invisibles en Google Docs…»): cerrada el 20-dic, 03:5x.
- Renovación de los VPS de OVH y del Cloud de SiteGround: se renuevan solos (Carlos, 20-dic).
- iap.z4st.com: se deja caer el 24-dic (qn12).
- Control del gasto en subagentes (pendientes-control-del-gasto-en-subagentes-y-modelo.md): cerrado el 20-dic, 02:47.
- Permisos de escritura: qué necesita OK de Carlos (pendientes-permisos-de-escritura.md → «Permisos de escritura…»): CERRADO el 20-dic por su sesión. Queda, hacia el 23-dic, preguntar a Carlos qué tal va la prueba de las reglas de la memoria con OK (en «Mantenimiento del Cerebro de Zerebro»).
- Copia de seguridad de agent-hz498 (pendientes-copia-de-seguridad-de-agent-hz498.md → «Copia de seguridad de agent-hz498: no tiene ninguna»): CERRADO el 20-dic, según su título; lo que queda de la copia, en «Copia de agent-hz498» (grupo 4).
- `z4-gdocs-entrada.py` rechaza horas futuras (pendientes-z4-gdocs-entrada-py.md → «`z4-gdocs-entrada.py`: rechazar horas futuras en el texto»): HECHO el 27-dic, según su título.
- Títulos en Google Docs: hecho el 20-dic, 02:4x, según `.claude/tarea-forma-de-trabajar.md` (qn12). Su bloque (pendientes-titulos-en-google-docs.md) no lo dice: cerrarlo allí.
