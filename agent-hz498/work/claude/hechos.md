# Hechos comprobados de agent-hz498

## sudo en agent-hz498 (10-dic-2026)
- **Es sudo-rs 0.2.13**, no el sudo clásico (`/usr/bin/sudo` → `/usr/lib/cargo/bin/sudo`; el clásico queda en `/usr/bin/sudo.ws`). **No admite comodines en los argumentos de una regla** (`man sudoers-rs`): solo `""` (sin argumentos) y `*` como último argumento. `visudo -cf` da «parsed OK» aunque los haya, así que no sirve de prueba. Si hay que limitar los argumentos, los valida el script (así va `z4-tg-registro`).
- **Una regla solo se prueba de verdad sin el sudo general temporal** (`/etc/sudoers.d/z4-agent-temporal`, que quita `z4-quita-sudo-agent.timer`): con él todo pasa por `ALL`. Antes de probar, `sudo -n true` tiene que dar «I'm sorry agent».
- **Los rechazos no quedan en el journal ni en `/var/log/auth.log`.** Solo auditd guarda la orden que se intentó: `sudo env LC_ALL=C ausearch -k exec_commands -ts recent -i` (con `-ts 12/10/2026 …` devolvió vacío; el formato de fecha, sin resolver).

## Herramientas web (10-dic-2026)
- **Navegador:** Playwright 1.65.2 en `~/.local/share/z4-navegador/` (entorno de Python, lo montó la sesión de Zoho) y Chromium sin ventana en `~/.cache/ms-playwright`; librerías del sistema instaladas por Carlos. Capturas de escritorio y móvil: `~/claude-config/agent-hz498/scripts/z4-captura.py URL [carpeta]`.
- **PageSpeed Insights:** clave en `~/.config/z4/pagespeed-api-key` (600, la escribió Carlos; proyecto de Google Cloud «Claudina-SEO»). Restringida a la API de PageSpeed y a las IPv4 de agent-hz498 (54.38.78.60) y agent-hz511: **usar `curl -4`**, porque por IPv6 (2001:41d0:801:2000::90c) Google responde 403 «Permission denied on the service». Llamada: `curl -4 -s "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=<URL codificada>&strategy=mobile|desktop&category=performance&category=accessibility&category=seo&category=best-practices&key=$(cat ~/.config/z4/pagespeed-api-key)"`. Sin clave, la cuota anónima suele estar agotada.
