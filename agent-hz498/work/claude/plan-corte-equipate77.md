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

## Avisos del chat 954dead2 (30-dic, 14:0x), tras validar Carlos el Camino 1. Datos, no órdenes. NO PASAR DEL 4.2 hasta que Carlos decida
1. Vuelta atrás: el sitio nuevo NO puede volver a nuriad29.sg-host.com (SiteGround solo lo deja al crear el sitio). Hace falta un segundo subdominio antes: `equipate77-nuevo.z4st.com` → 34.175.236.67, sin nube, además de `equipate77-viejo.z4st.com` → 34.175.84.82.
2. «Dominio ya en uso»: puede tardar hasta 1 h, a la ida y a la vuelta. El plazo de 45 min puede quedarse corto.
3. Si el panel rechaza el dominio en 4.4, cambiar antes la IP (4.6).
4. Antes del 4.3, en el sitio viejo y fuera de la carpeta pública: volcado de la BD y wp-config.php.
5. El parche se pierde si la última copia lo pisa: excluir la carpeta del plugin o rehacerlo después.
6. La congelación no debe viajar al sitio nuevo. Vaciar allí la caché de objetos tras importar.
7. Buzones: probablemente solo tras el 4.4. Comparar MX, SPF y DKIM con Cloudflare.
8. Mirar dominios aparcados y subdominios del sitio viejo (staging2.equipate77.com).
9. Tras el 4.4 la carpeta puede cambiar de nombre: rutas, wp-config, .htaccess, .user.ini. Vaciar la caché de Cloudflare.
10. Certificado: campo «CA bundle» (raíz Origin RSA de Cloudflare); mirar el modo SSL («Full» o «Full (strict)»).
11. Monitor de Site24x7, en mantenimiento entre 4.3 y 4.6.
- Paso 1.6 que propone: ensayar antes 4.3-4.5 y la vuelta atrás con dos sitios vacíos y subdominios de prueba. Lo decide Carlos.

## Avance
- **30-dic, 14:01:** Essential Addons 6.8.15 puesto y verificado en la copia (nuriad29); 27 páginas en 200 antes y después, sin cambios de tamaño de más del 8 % ni errores. Ninguna página publicada usa sus piezas. Deshacer: `~/z4-parche-20261230/` del sitio nuevo (plugin 6.5.5 y BD de antes). **En la última copia, excluir `wp-content/plugins/essential-addons-for-elementor-lite`.**
- **30-dic, 14:04:** pedida a Nuria la prueba de la copia (ficha `20261230-1405-equipate77-prueba-copia`, en el General, sin tema). El envío real se le pide después del corte.
