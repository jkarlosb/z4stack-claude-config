# Tarea: IAP leads - Google Ads y formularios de diciembre

Chat: «IAP leads - Google Ads y formularios de diciembre · be175fa3» · https://claude.ai/code/session_01RiKWLjuXyvXEYSxD1pe6Q6 · `claude --resume be175fa3-7d03-5c7f-bc22-f0a6f948c36c`. Creado: 22-dic-2026, 15:56. Último «Qué necesito de ti» usado: [7]. **Protocolo:** [Protocolo SEM](https://docs.google.com/document/d/1kGrWKOr2qMDRtQveDK12uNXS2I5FEGmsQ04NUsYhAMs/edit) y [Captcha](https://docs.google.com/document/d/1XK67CBNJz3u3coSVn9xIdDaz10s0nRtHWCnv5v4O0Ro/edit). **Skill:** `z4-sem` (instalada el 22-dic).

## Objetivo y alcance
- Saber por qué IAP (VIP) recibe menos formularios: ¿llega menos gente o llega igual y no se registra?
- **Solo lectura**: nada cambia en la web ni en Google Ads sin OK de Carlos. Los arreglos en la web, después de la migración (chat «IAP migración - A.4/A.5 y camino al corte»).

## Medido (22-dic, hasta las 16:18)
- **Error corregido:** «noviembre 40 frente a 12» no era comparable (22 de los 40 eran del 9, entonces boletín). Bajón claro: diciembre.
- **716 sin pruebas de Z4.** 2025: oct 21, nov 15, dic 9 (8 hasta el 22). 2026: ene 21, feb 9, mar 18, abr 8, may 5, jun 5, jul 7, ago 11, sep 12, oct 20, nov 11, **dic 1 (5-dic)**. 17 días sin ninguno; hueco mayor desde el 1-oct, 8 días; **desde 2024 los hay de 35, 26, 22, 18 y 15 (error mío en [2]: «no parece casualidad» solo miraba desde octubre)**. Pruebas de Z4: 3, 18 y 19-dic, entraron.
- **Formulario 9** (portada y 4 páginas de país): 41 en total, último el 16-sep; solo 3 con todos los campos. Casi no se usa.
- País: opciones guardadas iguales al HTML en los dos. Descartado.
- Vistas del 716 (contador, puede incluir robots): nov 72/día, dic 85/día.
- Nonce exigido; el 22-dic a las 16:00, vigente en todas las páginas miradas. Captcha v3, umbral 0,5. Al enviar: mensaje, sin redirigir. No se guarda la página de origen.
- Servidor (20 al 22-dic; no hay registros antes del 19-dic, 23:56): 406, 19, todos robots; 403 y 429, casi todos con conducta de robot; 9 casos sueltos sin clasificar, 2 en /contacto/ (20-dic, 07:01 y 11:38). Lo que corte Cloudflare no se ve ahí.
- Navegador, POST cortado: el envío se monta bien (`~/work/iap-hz512/20261222-1556-iap-leads/form-sin-envio.py`).
- **Ads, €/día (doc SEM, capturas):** 30-oct: Canadá 17, USA 1, Display 12. 30-nov: 11, 6, 9,60. 4-dic: 10, 3,33, 13,20. En las capturas, «Formulario de contacto» sale bajo Canadá y no bajo Display (lectura mía, sin confirmar). Campaña USA: «Lead form asset is disapproved» desde el 30-oct como tarde.
- Ads, 21-nov a 20-dic (Aida): 0 conversiones de formulario y 37 clics en teléfono y correo. En esas fechas entraron 6 formularios reales: o no venían de Ads, o no se miden.
- Historia: 18-may-2026, Nuria puso al 9 los campos del 716; 30-jul, el 716 rechazaba EEUU y Canadá y Maka recreó el campo (`select-2`; el 9 sigue con `select-1`); 1-oct, Nuria editó los dos (enlace del folleto).
- GTM v23: la conversión de Ads del formulario solo salta con el 716; el 9 no se mide.
- No explican el hueco: las caídas del 18 al 21-dic (el último real es del 5) ni «Configuración errónea» de Ads (es medición).
- Precedente (doc SEM, 23-sep-2025): 10 días sin leads por el captcha tras un mantenimiento.

## Medido después (22-dic, 18:21): documentado en Drive (doc SEM, sugerencias)
- 716 en diciembre: 14 (2024), 9 (2025), 1 (2026); del 6 al 22: 8, 4 y 0. Diciembre es temporada alta (clientes, dic-jun; inversión, sep-jun; baja, jul-ago).
- Cloudflare, 30 días: 0 envíos bloqueados; ningún 406 ni 429 desde España. La gente de España sigue entrando en las páginas con formulario (muestra).
- Search Console, 1 al 19-dic: 96 clics frente a 132 en 2025.
- Ads: **el cambio del 4-dic no parece la causa.** Búsqueda Canadá, 90 clics y 0 formularios en diciembre (se esperaban 1,5; 23 % de que salga 0 por azar). Display: 2.704 € desde sep-2025 y 2 formularios.
- **Quedan dos explicaciones:** el captcha rechaza a personas, o llega gente menos interesada (con azar).

## Medido con Analytics (22-dic, 19:45): documentado en el doc SEM (sugerencias)
- **La gente llega igual, pero casi nadie empieza el formulario:** del 6 al 21-dic, 15 (2024), 3 (2025) y 2 (2026); media por 16 días, 7,2; con 2 o menos, 9 % de los periodos. Visitas de España a esas páginas: 113, 111, 134. Diciembre de 2025 también se paró desde el día 7 (matiz a «no es mes flojo» de [3]).
- El captcha no explica que no empiecen; con 2 que empiezan, 0 envíos sale por azar un 17 %.
- 1 al 21-dic frente a nov: buscador 16/31, Display 75/49, búsqueda de pago 54/60 con la mitad de atención.
- Captcha: una sola clave (acaba en `YE1f`). **Corregido (20:10): no es la del panel de Carlos** (`2CTg`, la de la web antigua de Z4, 2024; por eso da 0). La de Dobuss era `R915` (hasta el 18-sep-2025). La actual aparece entre el 18-sep y el 3-oct-2025: la puso Z4 en el arreglo del 23-sep; cuenta de Google sin localizar.
- **Display sale en apps y webs dudosas** (X 1.011 clics; taboolanews.com 893, 134 €; Tinder, Badoo; `lsmagazineimg.com`, 43, no abrirla). Sin exclusiones propias. Datos: `20261222-1556-iap-leads/ads-4.txt`.

## Siguiente paso exacto
1. **Respuestas a [5] (22-dic, 20:2x):** OK a cambiar la clave del captcha con la migración (apuntado en pendientes → «Migración de IAP…»); OK a mover la investigación a SEM: **hecho y cotejado** (45 de 45 párrafos; en el historial web quedan un resumen con enlace y la clave). Lectura en «reCaptchas»: Carlos puso el rol «Lector»; no se ha podido probar porque falta activar la API de reCAPTCHA Enterprise en `backups-automaticos-38732` y saber el ID del proyecto «reCaptchas» (pedido en [6]; recomendado el rol «reCAPTCHA Enterprise Viewer»). **20:27: Carlos cambia el rol a «Visualizador de reCAPTCHA Enterprise» (captura); probado: la API sigue sin activar y falta el ID (pedidos en [7]).** Prueba: `lectura-google/recaptcha.py`. Las sugerencias del historial, las mira Carlos «luego» (no volver a pedirlo). Display: a la lista viva (pendientes → «SEM de IAP: mejoras por hacer»), sin tocar nada.
2. Envío de prueba real: lo hace Carlos con la migración (22-dic: hasta entonces, nada que le llegue a Borja).
3. Nonce de portada y Canadá móvil después de la 01:00 del 23-dic (viejos: 716 `3d3aaf9233`, 9 `d298509d5e`).
4. Después de la migración: decidir qué se hace con Display (presupuesto) y volver a mirar cuánta gente empieza el formulario a mediados de enero.

## Accesos (probados el 22-dic, solo lectura; scripts en `20261222-1556-iap-leads/lectura-google/`)
- Search Console, Ads y Cloudflare funcionan. Ads está dado en la gestora de Z4: se ven las 20 cuentas (Carlos lo deja así, 22-dic); aquí solo se lee IAP (8152899780). GA4: propiedad 356048641. Lectura: `~/claude-config/scripts/z4-google-leer.py`.
- Docs SEM (con sugerencias) y Consultoría (historial vacío), leídos el 22-dic. La documentación interna de IAP (34 MB), por partes y sin saber si tiene sugerencias.

## Aprobado por Carlos (22-dic, respuesta a [1])
- 1: OK a leer en Dinahosting con el certificado de la migración (hasta las 06:53 del 23-dic): envíos sin datos personales, configuración de los formularios y registros. Solo lectura.
- 2: en vez de pedir capturas a Aida, prefiere acceso de solo lectura para Claude en Search Console, Google Ads y GA4. El mensaje a Aida no se ha enviado.
- 3: dado acceso de comentador a los documentos pedidos (SEM y Consultoría). Leídos.
- Respuesta a [2]: OK a usar la clave de la cuenta de servicio (GA4, Search Console y Ads de IAP) y la de Cloudflare de IAP, solo para visitas y bloqueos. La prueba de envío la hace Carlos, no antes de la migración si se puede.
- Respuesta a [3] (19:37): OK a la skill `z4-sem` (con los documentos de Z4 por delante) y a la línea de `z4-relevo`; acceso de Ads a toda la gestora, se queda, con medidas para que la clave no se filtre.
