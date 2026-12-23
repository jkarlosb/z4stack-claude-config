---
name: z4-entregar-tarea
description: Entregar una tarea terminada, o una parte, a quien la pidió en Z4 (Aida, Nuria, Carlos) por Telegram o por el chat - mencionar a la persona, documentarlo antes en Drive con capturas, pasar el enlace y adjuntar alguna captura en Telegram. Úsala siempre antes de escribir a alguien que algo está hecho, listo, publicado, corregido o terminado, también si aún queda algo pendiente.
---

# Entregar una tarea a quien la pidió
(Carlos, 17-dic-2026: «Así es como se entrega una tarea que te solicitan… Es muy importante esto». Entregué a Nuria la accesibilidad de alavelayachting.com sin mencionarla, sin documento y sin capturas.)

**Excepción: si Carlos dice «ya» o es una noticia que el equipo espera, el aviso va primero**: un mensaje corto con el dato comprobado y la mención, antes que nada más. La documentación y la captura van después, con el enlace en un segundo mensaje. (Carlos, 23-dic-2026: la IP de Muriblat.)

**El mensaje de «ya está» es lo último, no lo primero.** Antes de enviarlo, en este orden:

1. **Documentado en Drive.** La entrada está escrita en el historial del cliente (o en el documento que toque: sección O del global; cómo se escribe, skill `z4-google-docs`). Si el cliente no tiene documento, se propone crearlo a Carlos al empezar la tarea, no al final. Si falta su OK para escribir, se le pide antes de entregar.
2. **Con capturas en el documento**, para que quien lo lea entienda qué se ha hecho sin saber de técnica: antes y después, o el resultado. Cada una con una línea que diga qué se ve. Se miran antes de subirlas: sin avisos de cookies encima, contraseñas ni datos personales. El «antes» se captura antes de tocar nada: luego ya no se puede.
3. **Compartido** con quien la pidió y con el resto del equipo que lo necesite, también los ficheros que se entregan (un Excel, un PDF), enlazados desde la entrada.
4. **Mensaje a quien la pidió:**
   - **Con su mención** (`@ndiaz`, `@aydoka7`, `@carlosbernardez`): sin ella no le salta el aviso. Quien pidió la tarea siempre tiene que enterarse de que está hecha.
   - Primero, qué está hecho y cómo ha quedado, sin jerga. Después, el **enlace directo a la entrada** (`…#heading=<headingId>`) y a lo que se entrega.
   - Si falta algo, qué falta y qué necesito de esa persona, numerado y con fecha.
   - **Como hecho, solo lo comprobado, diciendo qué cubre la comprobación; nunca atribuir a una persona un cambio sin un dato.** (OK de Carlos, 21-dic-2026: en alavelayachting.com di por seguro que red.es usa PageSpeed, sin haberlo comprobado, y dije que unos enlaces los había puesto Aida, sin ningún dato.)
5. **Alguna captura en el propio Telegram**, la que más contexto dé. `z4-telegram-enviar` solo manda texto: se deja el PNG en `/srv/z4-bandeja/<tarea>-captura-N.png` y se le pide a Zentralita por `SendMessage` (skill `z4-zentralita`), con el tema, el número del mensaje al que responde y el pie de foto.

**Antes de enviar, repaso:** ¿mención?, ¿enlace a la entrada?, ¿capturas en el documento?, ¿captura para Telegram?, ¿lo que falta está dicho? Si algo no se puede cumplir, se dice a Carlos antes de entregar.

Si el que lee es un cliente, además la skill `z4-respuestas-clientes`.
