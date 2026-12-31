---
name: z4-accesos-servidor
description: Dar de alta, cambiar, comprobar o quitar el acceso de Claude (agent, agent-web, agent-root o hosting compartido con la CA) en un servidor o hosting de Z4, y elegir con qué nivel entra (lectura, estándar o root). Lleva la tabla de servidores con sus alias SSH, niveles y caducidades (servidores.md). Úsala siempre antes de entrar en un servidor por ssh, scp, sftp o sshfs (la primera vez en cada chat y tras compactar), antes de pedir un certificado, de dar de alta o cortar un acceso de Claude, de entrar con un nivel que aún no tiene, o cuando alguien pregunte qué servidores o qué acceso tiene Claude, y antes de decir que no tiene uno.
---

# Acceso de Claude a un servidor o hosting
**Lee ahora [servidores.md](servidores.md), entero:** tabla de servidores y alias, firmas, root, `agent-web`, sshfs y excepciones (venía de `work/CLAUDE.md`; 31-dic-2026).

Protocolo (lo manda, léelo entero antes de empezar): [Protocolo de alta de servidores](https://docs.google.com/document/d/1D6YHZltvRB799abeK1seFcOSpnzEvn4syi4x-4xlu-0/edit), apartado **«D. Acceso de Claude a servidores existentes y hostings de terceros»**, y los apartados que enlaza: C (agent y agent-root), B (agent-web y la lectura en z4stack) y A.4 (AllowUsers). Los pasos viven ahí; aquí, solo la lista corta. Skill creada el 17-dic-2026 (OK de Carlos, qn1 punto 2); el D es nuevo: la próxima vez que se pase por él, recuérdale a Carlos que lo vuelva a pensar.

## Lista corta
1. **Dónde está hoy:** fila del servidor en [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0) (manda; columnas «Acceso de Claude», «Bloque SSH» y SO), tabla de [servidores.md](servidores.md) y `~/.ssh/config`. Si no cuadran, díselo a Carlos con el dato. **La columna «Bloque SSH» de «Servers» la rellena una fórmula: no se escribe en ella; se cambia el dato en su columna (nombre, IP, puerto, usuario, estado) y se relee la fila 1** (31-dic-2026: un texto fijo en una celda la dejó vacía 9 días; lo comprueba `z4-servers-revisa.py`).
2. **Primera vez en ese servidor:** skill `z4-servidor-nuevo`.
3. **Nivel:** el más bajo que baste (lectura = diagnóstico, logs incluidos; estándar = contenido WordPress; root = estructural). Avisa a Carlos y recomiéndaselo con la orden de `z4-firma` lista (duración y motivo), con las llaves de `~/.ssh/z4-ca-mac/llaves/`.
4. **Alta:** el orden del D (servidor propio o hosting compartido). Scripts en `~/claude-config/agent-hz498/scripts/` (`z4-alta-servidor.sh`, `z4-alta-agent-web.sh`, `z4-alta-logs.sh`); cada uno lleva su «Deshacer» en la cabecera. Lo que pide root lo ejecuta Carlos, o Claude con `agent-root` y su OK.
5. **Probar entrando de verdad** antes de darlo por hecho.
6. **Último punto, sin él no se termina:** apuntarlo en Z4 Servers, `~/.ssh/config`, tabla de [servidores.md](servidores.md) e historial del documento del servidor.

## Excepciones que no se saltan
- pr-prnoticias-hz492 (PR): sin acceso de Claude (comprobado el 17-dic-2026). Lectura decidida el 12-dic-2026 como `agent-diag` con script fijo forzado por sshd, sin montar; nada en PR sin Carlos presente (CLAUDE.md de agent-hz498, «Nunca»).
- Root por docker como akuario: solo con OK de Carlos y como excepción puntual.
