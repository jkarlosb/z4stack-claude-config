## Idea, sin decidir: ver los ficheros del servidor desde la app de claude.ai (Carlos, 17-dic-2026)
- **Sesión:** «Herramienta para Claude Code en servidor», https://claude.ai/code/session_01RiKWLijPWvw7oAwRH5KMqV (local `4ce09a8f-a89e-576f-ad3c-77dffa84b516`).
- **Estado:** solo idea; **no está decidido hacerla**. Carlos: «de momento lo dejamos así hasta que no haya algo mejor». Hoy usa claude.ai (Remote Control con tmux) más `ssh` por CLI.
- **Lo que querría:** una interfaz tan buena como la de claude.ai pero con lo de VS Code (conectar por SSH y ver y revisar el código). VS Code con Remote-SSH le resulta incómodo y la interfaz del plugin de Claude Code no le gusta tanto como claude.ai.
- **Probado el 17-dic:** enviar un fichero a la app con SendUserFile no funciona en estas sesiones («this session is not on a project thread»).
- **Opciones vistas (ninguna le convence):** (A) pegar el fichero o el diff en el chat; (B) script `z4-ver` que genera una página privada de claude.ai (Artifact) con colores de sintaxis o diff lado a lado, sin ficheros de secretos; (C) servidor web solo en localhost y vista previa de la app (sin probar si la app lo muestra con Remote Control).
- **Cuándo retomarlo:** si Anthropic saca algo nuevo que encaje (visor de ficheros en claude.ai o Remote Control, o una app de escritorio con SSH), o si Carlos lo pide.

