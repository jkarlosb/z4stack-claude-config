# Plan del corte de equipate77.com (Cloud 2 → Cloud 1). Preparado el 30-dic-2026, 03:47
Chat «SiteGround Cloud 1 y 2 - Consolidar en un solo servidor · b7894b34». Protocolo: [Protocolo de migración de webs](https://docs.google.com/document/d/1Bo5gOtsx87HFUmUby-6q_NipNL1-WpW4rGPE-AXEZa8/edit), Camino 1. **Pendiente del OK de Carlos (lista [29]): hora, buzones, parche y excepciones.**

## Cómo está (medido el 30-dic, 03:45, solo lectura)
- Fases 1 y 2 hechas el 29-dic. Mismo PHP (8.2.37), WordPress y plugins en los dos sitios. La web actual no tiene contenido ni pedidos nuevos desde la copia, ni desde la copia de Drive del 22-may-2026.
- Sin señales de intrusión: 3 administradores de siempre, sin PHP en uploads, núcleo igual al original, 0 peticiones con pinta de inyección SQL del 22 al 29-dic (lo que va dentro de un POST no se registra), 44 plugins cotejados y 15 de pago sin poder cotejar.
- `wp-config.php` y `.htaccess` los reescribe cada hora, hacia el minuto 39, casi seguro Solid Security (`itsec_cron`); el contenido no cambia.

- **La web envía por el Cloud 2:** WP Mail SMTP usa `c1102582.sgvps.net:465` con no-reply@. En el corte hay que crear no-reply@ en el sitio nuevo y poner en el plugin `c121554.sgvps.net` y la clave nueva (la escribe Carlos; no pasa por el chat).
- Essential Addons 6.5.5, con inyección SQL sin login (corregida en 6.8.13; dato del chat 026a0a77). Está igual en los dos sitios. Se propone probar el parche ya en la copia y dejarlo puesto.

## Vuelta atrás (4.9)
1. La decide Carlos. Plazo: 45 minutos desde el cambio de IP.
2. Guardar pedidos o formularios que hayan entrado en el sitio nuevo.
3. Cloudflare: IP de `equipate77.com` y `www` a 34.175.84.82.
4. Panel: dominio de vuelta al sitio viejo. Quitar la congelación.
5. Comprobar que la web carga sin caché desde el sitio viejo.

## Distinto del protocolo (para el OK de Carlos)
- 0.3: vale la copia de Drive del 22-may-2026 (no hay contenido posterior); la copia final del original se sube antes de borrarlo (F10).
- 1.5: el certificado de origen se crea en la misma sesión, para no guardar la clave privada en ningún sitio.
- 3.2: la prueba a mano la hace Carlos al empezar la sesión.
- El freno por carga va después del corte, cuando apruebe la v1.1.
