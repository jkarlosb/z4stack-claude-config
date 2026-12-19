---
name: z4-baja-web
description: Dar de baja la web o el hosting de un cliente de Z4 (no renueva, se va a otro proveedor o pide el cierre), siguiendo el protocolo de Drive «Cuando un cliente da de baja el servicio web» - fechas, renovación automática, copia, apagado, eliminación, monitor, Analytics, dominios y documentación. Úsala en cuanto alguien pida una baja, un cierre o eliminar un hosting o un servidor de un cliente, antes del primer paso, y al retomar una baja a medias.
---

# Baja de una web o un hosting
(Carlos, 17-dic-2026. Sale de la baja de ankalog.es.)

## El protocolo manda
**[Ciclo de vida web → «Cuando un cliente da de baja el servicio web»](https://docs.google.com/document/d/1lapryKmRqFnXiwhMPXKkNZ7FpcA0M5TK4Wug0yrspBQ/edit?tab=t.0#heading=h.redsyvwg9scx)**. Léelo entero cada vez, con sus enlaces: puede haber cambiado. Aquí solo está la lista para no saltarse ninguno:

1. **Paso nuevo (17-dic-2026):** fechas, renovación automática y **SEPA: antes de apagar nada, comprobar si el cliente lo tiene firmado**. Con SEPA, se renueva solo y solo es baja si el cliente la pide por escrito; sin SEPA, si no paga en la fecha que se le dio, es baja (Aida y Nuria, con OK de Carlos). Lo confirma Nuria. Una proforma con «Domiciliación bancaria» obliga a preguntarlo: en ANKA se miró con la web ya apagada. **Al llegar aquí, dile a Carlos que es un paso relativamente nuevo y pídele que lo vuelva a pensar.** Cuando lo confirme, quita el aviso del protocolo y esta frase.
2. Copia de fin de servicio, con md5, en Drive y en el disco externo.
3. Quitar las licencias de pago y revisar WP Statistics.
4. Entregar la web al cliente, si la quiere.
5. **Cuándo eliminar: norma nueva (18-dic-2026, OK de Aida, Nuria y Carlos), en el apartado «Esperamos al último día del mes»; sustituye a esa espera.** Quitar la renovación automática en cuanto se sabe que es baja; apagar el día que acaba el cliente; si el hosting está pagado solo hasta ese día, no se espera; si está pagado más, eliminar 15 días después y antes de que renueve; tarea en Asana. **Al llegar aquí, dile a Carlos que es nueva y pídele que la vuelva a pensar.**
6. Eliminar el servidor o el hosting.
7. Eliminar el monitor.
8. Google Analytics.
9. Dominios: dar de baja o transferir.
10. Otros servicios: Google Ads, Search Console, redes.
11. Borrar documentación y archivos del cliente, y guardar una copia de nuestro diseño sin datos personales.

Si el protocolo falla, falta algo o está anticuado, propón mejorarlo allí, como sugerencia. No lo arregles solo aquí.

## OK de Carlos
Uno para el plan y **otro, final, justo antes de eliminar**: no tiene vuelta atrás.

## Lo aprendido (todavía no está en el protocolo)
- **Apagar no es eliminar.** Si la fecha del cliente es anterior a la eliminación, se propone apagar la web ese día con un 503 que se pueda deshacer. No está en el protocolo: dilo y pide el OK.
- **Orden:** copia comprobada → suspender el monitor → apagar. Al revés salta la alarma de caída.
- **Copia:** comparar el md5 de cada fichero con el original y contar las tablas. Antes de subirla, `mantenimientos@backups-automaticos-38732.iam.gserviceaccount.com` tiene que poder escribir en la unidad (`z4-drive.sh -c`). Lleva datos personales: no se comparte.
- **Correo y DNS:** mirar dónde están el dominio, los DNS y los buzones antes de tocar nada. Si el dominio es del cliente, sus DNS y su correo no se tocan.
- **Documentar cada paso al cerrarlo**, con el dominio en el título y una captura que pruebe el resultado, y pasar enseguida los enlaces a quien pidió la baja (Aida, 17-dic-2026). Fechas y pagos, con la skill `z4-servicios-contratados`.
- **Al final:** quitar mi llave del hosting y pedir que desactiven el SSH; actualizar Z4 Servers (pestañas «Servers» y «Webs»).

Ejemplo completo: [baja de ankalog.es](https://docs.google.com/document/d/1iIinYh_olRsSblK-AnClpaWjXPhb5hemrm0X1AK4x3I/edit?tab=t.0#heading=h.qd9mg9725acg).
