---
name: z4-servidor-nuevo
description: Primera vez que Claude entra o trabaja en un servidor de Z4 - pedir y leer antes su documentación (Z4 Servers, doc del servidor, historial y ficha del cliente) y comprobar en solo lectura si quedan usuario, grupos o llaves de Yago o de Maka (macconian), con la huella de la llave de Yago y cómo proponer la baja. Úsala antes de entrar por primera vez en un servidor o de dar de alta el acceso de Claude en él.
---

# Servidor nuevo para Claude
(Sección O del CLAUDE.md global, movida aquí tal cual el 15-dic-2026.)

## Antes de entrar, el protocolo de Drive
[Protocolo de alta de servidores](https://docs.google.com/document/d/1D6YHZltvRB799abeK1seFcOSpnzEvn4syi4x-4xlu-0/edit), entera la parte que toque:
- **Servidor recién contratado:** la parte A y, además, B (webs con z4stack) o C (agentes).
- **Servidor en marcha u hosting de terceros:** [apartado D](https://docs.google.com/document/d/1D6YHZltvRB799abeK1seFcOSpnzEvn4syi4x-4xlu-0/edit#heading=h.w03my9pmc5et). Su paso 1 es esta skill; el acceso se da con la skill `z4-accesos-servidor`.
- El apartado 0, A.9 y D llevan avisos de «Carlos lo vuelve a pensar»: decírselo en la primera respuesta.

## Documentación previa y restos de Yago o de Maka
- Equipo: Yago ya no trabaja en Z4 Studios (dic-2026). No cuentes con él para avisos ni tareas. En cada servidor, la primera vez que trabajes en él, comprueba (solo lectura) si tiene usuario (`getent passwd yago`), grupos o claves en algún `authorized_keys`: busca la huella `SHA256:O8gAAxPWoW/WQVbWI8Q3b/1orEfpTrocQB/AbqgjFMg` (RSA 4096, con el comentario engañoso `macconian@MacBook-Air-de-Daniel.local`). Busca las claves como root (`sudo find / -xdev -name 'authorized_keys*'`): un glob `/home/*/…` sin root no ve los home cerrados (3-dic-2026: en staging-hz499 se pasó por alto el de `macconian`). Apunta el resultado en el CLAUDE.md del proyecto y, si aparece algo, propón la baja: bloquear (`usermod -L -e 1`), quitar de `sudo` y `docker` y vaciar sus claves, con copia antes. Hecho: resources-hz458 (bloqueado el 1-dic), foros-hz470 (sin nada suyo) y staging-hz499 (sin nada suyo, 3-dic).
- **Servidor nuevo para Claude: pide antes su documentación.** La primera vez que vayas a entrar en un servidor, busca su documento (columna «Doc del servidor» de Z4 Servers, CLAUDE.md del proyecto) y pregúntame si hay más (doc del servidor, historial y ficha del cliente). Léela antes de entrar. (Carlos, 10-dic-2026)
- El usuario `macconian` de los servidores es de Maka (Daniel), no de Yago. Maka es un colaborador externo que nos ayuda de forma puntual, cada vez menos: no es del equipo fijo. (3-dic-2026) `macconian` está bloqueado en staging-hz499, foros-hz470, resources-hz458 y z4studios-com-hz455 (Carlos, 8-dic-2026; `z4-bloquea-usuario.sh`, copia en `/root/z4-baja-macconian-*`).
