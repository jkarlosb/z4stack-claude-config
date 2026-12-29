---
name: z4-sem
description: Google Ads y captación de clientes (leads) en webs de Z4 - auditar o crear campañas, cambiar la inversión, comparar formularios o conversiones entre meses, averiguar por qué llegan menos leads, leer Google Ads, Analytics (GA4) y Search Console en solo lectura. Úsala siempre que se hable de SEM, Google Ads, campañas, inversión en publicidad, conversiones, leads o formularios que bajan, antes de sacar el primer dato, y al retomar una tarea así.
---

# SEM y leads
**Lo primero y lo que manda es la documentación de Z4** (Carlos, 22-dic-2026: «debe mirar los docus de Z4 y protocolos de forma primordial»). Los pasos viven en Drive; aquí, solo cómo llegar a ellos y lo que necesito para ejecutarlos. No saco un dato ni propongo nada hasta haber leído lo que toca de los apartados 1 y 2, y en la respuesta digo qué he leído.

## 1. Documentos de Z4, según la tarea
Se parte del [Índice General → Dpto. Marketing Digital](https://docs.google.com/document/d/1oSEOhed9n7mZ1YGYMuV81u7SfVj5jQGLSpRQ-b5o4BY/edit?tab=t.0#heading=h.ktxamtpxjs4a), por si hay algo nuevo que no está en esta tabla.

| Tarea | Documento |
|---|---|
| Siempre | [Protocolo SEM](https://docs.google.com/document/d/1kGrWKOr2qMDRtQveDK12uNXS2I5FEGmsQ04NUsYhAMs/edit?tab=t.0#heading=h.dhx6u09akmic), entero |
| Conceptos, cuentas y accesos, pujas, inversión mensual, conversiones, leads basura | [Marketing Digital for dummies → SEM con Google Ads](https://docs.google.com/document/d/1ElvfT9_qNf3ftMWbnUth6b_bfYy6Upa1Fzx3S-Bfnk8/edit?tab=t.0#heading=h.25jja6510m7s): es enorme, solo los apartados de la tarea |
| Crear una campaña, briefing, alta o baja del servicio, colaboradores | [Creación de campañas en Google Ads](https://docs.google.com/document/d/1516S9xTdDLB1boahnd8AeHXUYKI6mROinwD7P3vHPTs/edit) (Aida) |
| Informe inicial, público objetivo, palabras clave, competencia | [Protocolo Marketing Digital](https://docs.google.com/document/d/1wKjkaThhlc9WtZw5NN-tirmsm67UYE2Z15-ZjhgwDg4/edit) |
| Medición: visitas, eventos, UTM | [Google Analytics](https://docs.google.com/document/d/1gShVcP9b7CosoyiSza5ak_ldYAJp3way0ngXSwFj-HI/edit?tab=t.0#heading=h.8uvmcq1t1eab) |
| Etiquetas | [Google Tag Manager](https://docs.google.com/document/d/1ElvfT9_qNf3ftMWbnUth6b_bfYy6Upa1Fzx3S-Bfnk8/edit?tab=t.0#heading=h.329nitv1xvqt) |
| Un formulario que no llega o rechaza a la gente | [Captcha](https://docs.google.com/document/d/1XK67CBNJz3u3coSVn9xIdDaz10s0nRtHWCnv5v4O0Ro/edit?tab=t.0) (las claves se migraron a Google Cloud el 19-nov-2025) |

Se leen con sugerencias (skill `z4-google-docs`). Si uno no se abre, pido a Carlos comentador de ese archivo y lo digo en la respuesta. Si el protocolo no cubre algo o está anticuado, lo digo y propongo el cambio.

## 2. Del cliente
- Su documento «Servicio SEM» (lista en el Protocolo SEM), su ficha interna (inversión por meses y **temporada alta y baja**) y su historial web (cambios en los formularios).
- `grep` del cliente y de «SEM» en `~/work/.claude/pendientes*.md`.

## 3. Comparar leads o conversiones: siempre así
- **Cada formulario por separado** y sin las pruebas de Z4 (`@z4studios`, `z4agente`). Mirar si alguno ha cambiado de uso (un boletín que pasa a ser de contacto).
- **Los mismos días en todos los años que haya**, no solo en el anterior, y con la temporada delante.
- **Todo el historial de huecos**, no solo los últimos meses, antes de decir que algo es raro.
- Con pocos datos, decir cuántos se esperaban y la probabilidad de que salga cero por azar.
- **¿La gente no llega, no empieza el formulario o no consigue enviarlo?** En GA4, `form_start` por mes frente a los envíos guardados en la web. Antes, comprobar que GA4 midió todos los días.
- En Ads, separar los formularios de los clics (teléfono, correo, WhatsApp): una conversión no es un lead. En Display, mirar si los anuncios salen en apps y juegos.
- (Carlos, 22-dic-2026, IAP: comparé noviembre sumando dos formularios y di por raro un hueco sin mirar otros años.)

## 4. Acceso, solo lectura
- `~/claude-config/scripts/z4-google-leer.py` (sin argumentos, enseña el uso): Ads, GA4 y Search Console. No puede cambiar nada.
- **Google Ads:** ve todos los clientes de la gestora de Z4; Carlos lo deja así para poder mirarlos (22-dic-2026). Leo solo los de la tarea y no mezclo datos de un cliente en lo de otro.
- **GA4 y Search Console:** cliente a cliente. IAP: propiedad `356048641`, `sc-domain:internationalacademicprograms.es`, Ads `8152899780`. Para otro, Carlos añade como Lector (en Search Console, Restringido) a `claudina-lector-docs@backups-automaticos-38732.iam.gserviceaccount.com`.
- **La clave no sale de `~/.config/z4/`:** ni se muestra, ni se copia a otra carpeta o servidor, ni va a git, a Drive o a un chat. Si sospecho que se ha filtrado, aviso a Carlos en el momento para que la borre en Google Cloud (proyecto `backups-automaticos-38732` → Cuentas de servicio → Claves).
- **Nunca se cambia nada en Google Ads sin OK de Carlos: gasta dinero.**

## 5. Al terminar
- Lo de Ads, en el «Servicio SEM» del cliente; lo de la web, en su historial, enlazados entre sí.
- Textos para el cliente: skill `z4-respuestas-clientes`.

## Pendiente
- Una skill de SEO aparte (pendientes de agent-hz498 → «Skills de SEO y SEM para Zerebro»).
