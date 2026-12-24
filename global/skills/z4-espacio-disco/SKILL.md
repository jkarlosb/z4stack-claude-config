---
name: z4-espacio-disco
description: Liberar espacio o averiguar qué llena el disco de un servidor de Z4 - qué medir y en qué orden, copias que ya están en Drive, registros, imágenes de Docker y binlogs. Úsala siempre que un disco esté lleno o por encima del 80 %, salte una alerta de disco, o alguien pregunte qué ocupa un servidor o qué se puede borrar.
---
# Espacio en disco de un servidor
**El protocolo manda, se lee entero:** [Servidores & Cloud → «Qué hacer cuando se llena el espacio de almacenamiento»](https://docs.google.com/document/d/1c64ouibsUl_8E22v87xhRqrzJJCd4kXi2la2x2qiY_w/edit#heading=h.4jn50vfwrwlt) → «Servidor con z4stack: qué mirar y en qué orden».
- Medir no necesita OK; borrar, mover o recortar, sí.
- Antes de decir que algo no tiene copia: contenedor `backups` del servidor, carpeta de la web en Drive y pendientes de la web. (24-dic-2026: dije que z4studios.com no subía nada a Drive y llevaba 5 días subiendo.)
- Nunca los `prune` de Docker (work/CLAUDE.md).
- Lo que tarde más de unos minutos, con `systemd-run` en el servidor.
