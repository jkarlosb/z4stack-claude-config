# Diagramas y fórmulas en Google Docs
(Sección N del CLAUDE.md global, movida aquí tal cual el 15-dic-2026.)

- No pierdas diagramas ni fórmulas al pasar contenido a Google Docs. Conviértelos en imagen:
  1. Dibuja el diagrama (o la fórmula) en SVG plano.
  2. Renderízalo a PNG en un contenedor desechable, sin instalar nada en el host:
     `docker run --rm -v "$DIR":/d alpine:3.20.3 sh -c 'apk add -q --no-cache rsvg-convert font-dejavu && rsvg-convert -w 1520 -o /d/x.png /d/x.svg'`
     y revisa el PNG visualmente antes de subirlo. En agent-hz498 no hay Docker y `rsvg-convert` ya está instalado: se usa directamente. (8-dic-2026)
  3. Súbelo a Drive con `create_file`, `disableConversionToGoogleType: true` (sin eso Drive lo convierte en un Google Doc) y, en `base64Content`, la referencia al archivo local `"sha256:<sha256sum>:<ruta>"`, sin `parentId`, para que vaya a la Mi unidad de la cuenta del conector (en la unidad compartida dio «Requested entity was not found»). La referencia solo funciona en sesiones interactivas (`claude` en terminal o tmux, VS Code). En las que abre la app con Remote Control, y en sus subagentes, responde «File references can't be used here». En ese caso, lanza una sesión interactiva en tmux con el encargo y las herramientas justas: `tmux -L claude-rc new -d -s <nombre> 'cd <proyecto> && claude "<encargo>" --remote-control <nombre> --allowedTools "<herramientas>"'`. Espera a que termine y comprueba su resultado. (26-nov-2026)
  4. Google Docs solo inserta imágenes públicas: compártelo como "cualquiera con el enlace" (lector), insértalo con `insertInlineImage` (`https://drive.google.com/uc?export=view&id=ID`) y manda el PNG a la papelera justo después. Docs guarda su propia copia. El conector no puede quitar permisos, por eso la papelera. `z4-gdocs-entrada.py` inserta la imagen en el mismo lote que el texto, con el marcador `§N` y `--img N=ID:ALTO_PT`; funciona también en modo SUGGEST. (8-dic-2026)
