## `z4-caida-comprobar --esperar`: que ninguna sesión improvise un bucle para ver si una web ha vuelto (OK de Carlos, 20-dic-2026, qn2 punto 2)
Sesión de origen: tg-caida-agencia-iap-20261220-2219 (https://claude.ai/code/session_01RiKWLmCg9VEocbYL1R2cMF, `claude --resume dbf7b7ae-2d9b-45df-97cd-62092309c357`).
- **Problema:** en la caída de IAP de las 22:14 dejé un bucle con `curl` que solo paraba con 200; la URL del monitor daba 302 desde las 22:20:29 y no vi la vuelta hasta las 22:34 (aviso al grupo 14 min tarde).
- **Objetivo:** modo `--esperar [minutos]` en `z4-caida-comprobar` que repite la comprobación completa (Site24x7, URL del monitor, portada sin caché) hasta «VEREDICTO: FUNCIONA» o el tope, para lanzarlo en segundo plano. Tipo: reversible (no cambia el modo de siempre). Instalarlo en `/usr/local/bin` lo hace Carlos (copia congelada, sección H del global).

