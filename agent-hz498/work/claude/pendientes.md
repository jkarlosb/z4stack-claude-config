# Pendientes — agent-hz498

Plan completo: `staging-hz499/.claude/pendientes.md` → «Alta de `agent-hz498`…» → «6-dic, 03:40» (vía libre de Carlos, pasos 6-9). Aquí, solo el avance.

## Alta de agent-hz498: avance (6-dic-2026)
- [x] Certificados en `~/.ssh/` (5; misma CA `SHA256:0Cmg…`; `admin-*` caducan el 9-dic a las 03:47 UTC, `agent-staging` el 13-dic). `~/.ssh/config` con staging (agent y admin) y foros, resources y hz455 (admin). Huellas de host comprobadas contra las dadas por Carlos y el informe de foros; solo ED25519 en `known_hosts`.
- [x] Fase 1, staging: sshfs 3.7.3 (ya instalado). Montaje como `www-data` OK; escritura `wp-content/z4-prueba-sshfs.txt` → `www-data:www-data 664`, borrado OK. Medido en `themes` (61 MB, 3722 entradas): `ls -R` 15 s por sshfs y 0,01 s por ssh; `grep -r` 132 s y 0,1 s. `journalctl -u ssh` registra el ID del certificado. Túnel `-L`: sin respuesta (000).
  - `authorized_keys` plantado (con permiso de Carlos): sin certificado, `Permission denied (publickey)`; fichero borrado. Sin hacer: prueba desde otra IP (el 22400 no responde por IPv6; sin conclusión).
  - Mejora posible (no hecha): opciones de caché de sshfs o `max_conns` si se edita mucho por sshfs.
- [x] Traspaso de staging (`claude-staging-hz499-20261206T025601Z.tar.gz`, sha256 `8a0c587f…` OK) y de foros (`claude-foros-hz470-20261206T030410Z.tar.gz`, sha256 `0aaacd46…` OK; empaquetado como akuario, sin `.credentials.json`) en `~/traspaso/`. Los `.tar.gz` siguen también en el origen (`/home/agent/traspaso/` de staging y `~akuario/traspaso/` de foros).
- [x] Un solo cerebro, primera parte: `~/.claude/CLAUDE.md` (idéntico en staging y foros), `cleanupPeriodDays: 36500`, carpetas `~/work/staging-hz499/` y `~/work/foros-hz470/` (CLAUDE.md, `.claude/*.md`, memoria), `~/work/CLAUDE.md` e `~/claude-config`.
- [ ] Fusión de contenido: los dos `pendientes.md` repiten temas («Alta de agent-hz498», «Seguridad de Claude en varios servidores»): dejar cada uno en un solo sitio. Los CLAUDE.md de proyecto aún hablan como si Claude estuviera en el servidor.
- [ ] Usuario `agent` en foros, resources y hz455: Carlos firma certificados `agent-*` (OK del 6-dic, bloque de firma entregado). Aplazado hasta tenerlos. Necesita root por el grupo docker (contenedor privilegiado en producción) y no sirve hasta que Carlos firme certificados `agent-*` de esos servidores. Los `admin-*` cubren hasta el 9-dic.
- [ ] Desinstalar los Claude de staging y foros (paso 9): aplazado; el plan pide que hz498 trabaje antes en los dos, y en foros solo entra con el certificado `admin` de 72 h. En foros `claude-rc` ya está inactivo.
- [ ] Respaldo del cerebro: deploy key de escritura en `claude-config` (propuesta), decisión de Carlos.
- [ ] Documentar en [agent-hz498](https://docs.google.com/document/d/1bTOruymQKUkge2nZ1WUw-1mAf6yYc1b2fRK2iVbyKa4/edit) → Historial (con `--editar`).
- [x] Listado oficial de servidores: columnas aprobadas por Carlos; hoja rellenada el 6-dic (34 servidores, muchos «Por confirmar»). Falta: que Carlos revise los «Por confirmar» y enlazar la hoja desde el README de `claude-config` cuando haya push.
- [ ] Antes del 9-dic a las 22:00 UTC: dejar de usar el sudo temporal y avisar a Carlos para que revise `ausearch -k exec_commands`. Usado hasta ahora solo para `sudo -n true` y comprobar `sshfs` (ya instalado).
