# Tarea: IAP leads - Google Ads y formularios de diciembre

Chat: «IAP leads - Google Ads y formularios de diciembre · be175fa3» · https://claude.ai/code/session_01RiKWLjuXyvXEYSxD1pe6Q6 · `claude --resume be175fa3-7d03-5c7f-bc22-f0a6f948c36c`. Creado: 22-dic-2026, 15:56. Último «Qué necesito de ti» usado: [1].

## Objetivo y alcance
- Saber por qué IAP (VIP) recibe menos formularios: ¿llega menos gente o llega igual y no se registra?
- **Solo lectura**: nada cambia en la web ni en Google Ads sin OK de Carlos. Los arreglos en la web, después de la migración (chat «IAP migración - A.4/A.5 y camino al corte»).

## Medido (22-dic, 15:56-16:05, desde fuera y con lo ya guardado)
- **Envíos por mes, los DOS formularios juntos** (la consulta del chat de migración no filtraba por formulario; el encargo decía «716»): 2025: oct 25, nov 40, dic 9. 2026: ene 22, may 7, jun 6, jul 10, ago 12, sep 13, oct 20, nov 12, dic 4. Sin sacar: ago-sep 2025 y feb-abr 2026 (suman 208).
- Diciembre: 1 real (5-dic) y 3 de Z4, frente a 8 en 2025 hasta el día 22 (de esos 8 no se sabe si alguno es de Z4).
- **Formulario 9** (portada y las 4 páginas de país): 41 envíos en total, el último el 16-sep-2026. El 716 (contacto, países y subpáginas): 347.
- Historia: el 18-may-2026 Nuria puso al 9 los campos del 716; el 30-jul Maka vio que el 716 rechazaba EEUU y Canadá («no existe el valor») y recreó el campo de país (hoy `select-2`); el 9 sigue con `select-1`. El 1-oct Nuria editó los dos (enlace del folleto).
- Navegador sin aceptar cookies, POST cortado antes de salir (`~/work/iap-hz512/20261222-1556-iap-leads/form-sin-envio.py`): 716 en escritorio y móvil y 9 en móvil montan el envío completo, con captcha y «Canada». No prueba lo que contesta el servidor.
- Forminator exige por defecto un código (nonce) que caduca a las 12-24 h y avisa en su código de que la caché puede hacer fallar envíos. Hoy todas las páginas miradas (26 de país en escritorio, 14 en móvil) lo tenían vigente. Portada y Canadá móvil, el más viejo: caduca el 23-dic a las 01:00 de Madrid.
- GTM v23: la conversión de Ads del formulario solo salta con el 716; el 9 no se mide. Ads recibió 0 conversiones de formulario y 37 de clics en teléfono y correo (21-nov a 20-dic, Aida).
- Presupuesto de Ads (documentación interna): nov 900 €, dic 800 €; sep-2025, 600 €.

## No explica la bajada
- Las caídas del 18 al 21-dic: el último envío real es del 5-dic.
- «Configuración errónea» de Ads: es medición, no impide enviar.

## Siguiente paso exacto
1. Con OK a entrar en Dinahosting (solo lectura): envíos por formulario, mes, país y página de origen, sin nombres ni correos; opciones guardadas del campo de país en el 9 y el 716; qué hace el formulario al terminar (¿redirige?); constante `FORMINATOR_FORCE_VALIDATE_SUBMISSIONS_NONCE`; respuestas a los envíos en `~/logs` desde el 15-dic.
2. Visitas: GA4, Google Ads y Search Console, oct-dic 2026 frente a 2025 (Aida o acceso de lectura).
3. Volver a mirar el código de portada y Canadá móvil después de las 01:00 (el del 716 viejo es `3d3aaf9233`; el del 9, `d298509d5e`).

## Sin acceso
- Docs «Servicio SEM: Google Ads - (IAP / Borja)» (`1lMaWQWBlNZCLGzQbXaXzddSBERk1bDlMLrLAkpsBGo0`) y «Servicio Consultoría y dirección Mkt» (`1X5H4P594j9Qi2PqMoTMwGE01y49EFbKHgDbj3pjzuow`): «Item not found».
- La documentación interna de IAP (34 MB), leída por partes y sin saber si tiene sugerencias.
