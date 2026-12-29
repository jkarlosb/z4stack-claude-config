## Agente contable: facturación mensual, Holded, Airtable y gestoría (Carlos, 20-dic-2026)
- **Problema:** la gestoría es un coste «muy alto» y la facturación mensual (Holded, Airtable) se hace a mano.
- **Objetivo (Carlos, 20-dic, 14:4x, literal):** «gestoría estamos pagando una pero me encantaría poder sustituirla por un agente si es posible, con garantías y fiabilidad. O al menos reducir el coste… Y que solo se necesite para verificar al agente o similar, que cueste mucho menos o se pague puntual o por horas de revisión». Prioridad: «puesto 10-15». Misma sesión que el bloque anterior.
- **Diseño recomendado (sin decidir; estructural: cobros, datos fiscales y bancarios):** agente aparte con identidad propia (usuario de SO y cuenta de Google propios, patrón Zentralita), que solo vea contabilidad, sin servidores ni navegación libre; prepara y deja evidencias, y una persona habilitada revisa y presenta. Zerebro no ve contabilidad.
- **Lo encontrado (20-dic, fuentes de proveedores, por verificar):** lo que hoy se automatiza bien es leer facturas, contabilizar, conciliar con el banco y avisar de plazos; el criterio fiscal y la firma de las presentaciones siguen en un profesional. El modelo «el agente prepara un paquete y el asesor revisa» coincide con lo que quiere Carlos. Fechas de Verifactu: las fuentes se contradicen (1-ene-2027 para sociedades según una; otra cita un decreto de nov-2026 que lo lleva a 2028, pendiente de convalidar): mirar en la AEAT antes de decidir nada.
- **Siguiente paso exacto (cuando toque):**
  1. Carlos dice qué hace hoy la gestoría (modelos, nóminas, cuentas anuales, consultas), cuánto cuesta y si hay permanencia.
  2. Mapa de opciones (regla E): gestoría actual; gestoría por horas o de revisión; agente propio + revisión; software con IA dentro (lo que traiga Holded); no cambiar.
  3. Accesos: API de Holded y de Airtable (ya pedido: pendientes → «Desde Telegram», 10-dic, «Acceso de Claude a Airtable y Score»), siempre lectura primero.
  4. Piloto en paralelo con la gestoría un trimestre antes de cambiar nada (Filosofía: hacerla reversible).
- **No mirado:** responsabilidad legal si el agente se equivoca en una presentación, RGPD de pasar datos fiscales por una IA, y si la gestoría actual ofrece tarifa de revisión.

