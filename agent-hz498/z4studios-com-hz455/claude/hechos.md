# Hechos comprobados de z4studios-com-hz455

## Landings de servicio (comprobado el 9-dic-2026, landing «Agentes IA», borrador 13354)
- Página con plantilla `page-servicios.php` + término `servicios` de la taxonomía `page-cat`. Así salen los campos ACF `z4_*` (cabecera `z4_antetitulo`, `z4_primer_titular` con `[typed …]`, `z4_subtitulo`, botones; bloque `z4_btc_*` + tarjetas `z4_bc_*`; imagen+texto `z4_btif_*`; cita `z4_bp_*` con foto del autor; FAQ en el repetidor `z4_preguntas_faq`; `z4_cta_text`) y la plantilla del Theme Builder 5838.
- Bloques compartidos (plantillas de Elementor, no se editan desde una landing): 5410, 5452, 6026, 7170, 6806, 6640, 6570, 6458, 7682 (subvenciones), 7434, 6951 (FAQ); cabecera 53, pie 3461.
- Protocolo interno: crear la página de cero e insertar la última plantilla de Elementor «Servicios»; clonar es «no recomendado» (WEB - Z4 STUDIOS, «Protocolo crear una landing de servicio»).
- **Al clonar por script, no copiar `_elementor_css`** (ni cachés de Elementor): Elementor cree que el CSS ya existe y no genera `uploads/elementor/css/post-<ID>.css` → página sin fuentes ni márgenes (borrador 13354: el 404 de su CSS está comprobado; que la causa sea `_elementor_css` copiado está **por confirmar** con root).
- `wp db export` / `wp db query` fallan por TLS (certificado autofirmado de MySQL): `wp db export - --skip-ssl-verify-server-cert`. `wp db query` no admite ese arreglo; leer por `wp eval-file` (PHP).
- `agent-root` + `sudo -n sh -c` es dash: `set -o pipefail` falla; usar `bash -c`.
