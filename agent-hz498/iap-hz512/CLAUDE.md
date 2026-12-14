# CLAUDE.md — iap-hz512 (producción en preparación: IAP)

> Claude trabaja desde agent-hz498. Las rutas son de iap-hz512. Accesos (alias en `~/.ssh/config`): lectura `iap-hz512` (agent, principal `agent-iap`, hasta el 6-ene-2027), root `iap-hz512-root` (agent-root, `root-iap`, certificado corto) y `iap-hz512-web` (agent-web, `web-iap`: solo `sudo -n z4-wp` y `z4-wp-copia`). Firmar: `z4-firma <principal> +30m ~/.ssh/z4-ca-mac/llaves/z4-iap-hz512.pub "<tarea>"`. Puerto 22 hasta A.4 del Protocolo; después, 22512 (cambiar `Port` en los tres alias). Llave temporal de `ubuntu`: `~/.ssh/z4-iap-hz512-alta` (caduca el 20-dic; se retira al bloquear `ubuntu`).

## Qué es
VPS-3 2027 de OVH en Estrasburgo, 51.255.174.147 (IPv6 2001:41d0:404:200::8885), `vps-b6cfd360.vps.ovh.net`, Ubuntu 26.04. Servidor nuevo para **internationalacademicprograms.es (IAP, web VIP)**, que hoy sigue en Dinahosting. z4stack en `/z4/web` (de akuario), rama local `internationalacademicprograms.es`, nginx 1.30.9.

## Documentos
- Servidor: [iap-hz512](https://docs.google.com/document/d/14BUy7s-da1uiTXetAY1Ij_fTndtd8YYmvxYl7L0JQkw/edit) (edición directa, OK del 13-dic).
- Historial del cliente: [IAP - Servicio web y Historial Web (PARTE 2)](https://docs.google.com/document/d/1QVyMo3SV0oLZHTrMxLWB7Hg_LO2zFD-v0-dpEAYMCxw/edit). **Cada entrada en iap-hz512 lleva su línea con enlace aquí, en el mismo paso** (14-dic-2026: la migración llevaba dos días sin aparecer en el historial).
- Ficha interna: [Documentación interna - IAP](https://docs.google.com/document/d/1CooIWetqcOxhaWtxPNU3AzCcdnJWW4LDWjq28OANIrw/edit).

## Estado
Pendientes: `~/work/.claude/pendientes.md` → «Migración de IAP a iap-hz512».
