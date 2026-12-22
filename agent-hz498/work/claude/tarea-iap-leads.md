# Tarea: IAP leads - Google Ads y formularios de diciembre

Chat: «IAP leads - Google Ads y formularios de diciembre · be175fa3» · https://claude.ai/code/session_01RiKWLjuXyvXEYSxD1pe6Q6 · `claude --resume be175fa3-7d03-5c7f-bc22-f0a6f948c36c`. Creado: 22-dic-2026, 15:56. Último «Qué necesito de ti» usado: [2].

## Objetivo y alcance
- Saber por qué IAP (VIP) recibe menos formularios: ¿llega menos gente o llega igual y no se registra?
- **Solo lectura**: nada cambia en la web ni en Google Ads sin OK de Carlos. Los arreglos en la web, después de la migración (chat «IAP migración - A.4/A.5 y camino al corte»).

## Medido (22-dic, hasta las 16:18)
- **Error corregido:** «noviembre 40 frente a 12» no era comparable (22 de los 40 eran del 9, entonces boletín). Bajón claro: diciembre.
- **716 sin pruebas de Z4.** 2025: oct 21, nov 15, dic 9 (8 hasta el 22). 2026: ene 21, feb 9, mar 18, abr 8, may 5, jun 5, jul 7, ago 11, sep 12, oct 20, nov 11, **dic 1 (5-dic)**. 17 días sin ninguno; hueco mayor desde el 1-oct, 8 días (31-oct a 8-nov). Pruebas de Z4: 3, 18 y 19-dic, entraron.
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

## Siguiente paso exacto
1. Con OK: token `~/.config/z4/cloudflare-iap-lectura` para ver visitas por día y bloqueos de Cloudflare (hasta donde llegue el plan).
2. Con acceso de lectura (GA4, Search Console, Ads): sesiones y clics por campaña, página y dispositivo, 1-oct a 22-dic, 2026 frente a 2025; clics en teléfono y correo por día.
3. Con OK: un envío de prueba de verdad, desde un móvil y entrando como un visitante de anuncio.
4. Nonce de portada y Canadá móvil después de la 01:00 del 23-dic (viejos: 716 `3d3aaf9233`, 9 `d298509d5e`).

## Accesos (documentación oficial, 22-dic)
- La API de Ads ya no pide developer token (desde el 9-sep-2026): va por proyecto de Google Cloud, nivel Explorer para cuentas reales; admite cuenta de servicio como usuario. Si vale «solo lectura», sin confirmar.
- Search Console: basta «Restringido»; solo un propietario añade usuarios. Hay avisos de usuarios (último, 14-sep-2026) de que GA4 y Search Console rechazan cuentas de servicio nuevas.
- Docs SEM (con sugerencias) y Consultoría (historial vacío), leídos el 22-dic. La documentación interna de IAP (34 MB), por partes y sin saber si tiene sugerencias.

## Aprobado por Carlos (22-dic, respuesta a [1])
- 1: OK a leer en Dinahosting con el certificado de la migración (hasta las 06:53 del 23-dic): envíos sin datos personales, configuración de los formularios y registros. Solo lectura.
- 2: en vez de pedir capturas a Aida, prefiere acceso de solo lectura para Claude en Search Console, Google Ads y GA4. El mensaje a Aida no se ha enviado.
- 3: dado acceso de comentador a los documentos pedidos (SEM y Consultoría). Leídos.
