---
name: z4-baja-usuario-foro
description: Dar de baja a un usuario que pide borrar su cuenta en un foro de Z4 (iPadForos y los demás phpBB) - buscar todo lo suyo, copia, nick nuevo en sus mensajes públicos, borrado, comprobación y registro. Úsala en cuanto alguien pida borrar una cuenta o ejercer su derecho de supresión en un foro, antes del primer paso, y al retomar una baja a medias.
---
Protocolo (lo manda, léelo entero antes de empezar): [Dar de baja a un usuario de un foro (phpBB)](https://docs.google.com/document/d/18UcDcflPppckK3L-5r90rzs3UEt-udr9o9lhGxhscKE/edit). Lo que se aprenda, ahí y en el momento (edición directa).

1. Leer `~/work/foros-hz470/CLAUDE.md`. Acceso: el estándar, `ssh foros-hz470-web 'sudo -n …'` con certificado `web-foros`. No hace falta root.
2. **Nunca borrar mensajes públicos, tampoco si lo piden: se cambia el nick siempre. Los hilos de petición se ocultan. No se avisa a nadie, nunca** (Carlos, 31-dic-2026).
3. Buscar: `z4-foro-lista peticiones` y `personas`. Pasar a Carlos la lista (nicks, privados, IPs en el servidor) y esperar su OK. Los nicks nuevos los elige él: de persona real y libres (`nicks`).
4. IPs, correos y privados, solo en el servidor: nunca en el chat, en Drive ni en `claude-config`.
5. `z4-foro-baja prueba` y leer entera la salida; `copia`; `hacer` con una persona; `comprueba`; después, el resto. Si algo no cuadra, `deshacer`.
6. Mirar desde fuera, que Carlos lance `cifra`, y registrar en Red de foros sin nicks.
