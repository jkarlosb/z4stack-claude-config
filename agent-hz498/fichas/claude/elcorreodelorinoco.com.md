# Ficha: elcorreodelorinoco.com (El Correo del Orinoco)
<!-- z4-ficha (lo leen los hooks)
nombres: elcorreodelorinoco.com, elcorreodelorinoco, correo del orinoco, orinoco
ssh: pr-elcorreodelorinoco-hz442
-->
Cómo está la web HOY. El historial, los hardcodeos y los pasos de mantenimiento viven en Drive y aquí solo se enlazan. Sin contraseñas ni tokens.

**Revisada:** 30-dic-2026, 21:33, **solo con la documentación y desde fuera**: Claude aún no tiene acceso. La fecha de cada dato es la del documento del que sale.

## Qué es
- Web de noticias en WordPress, de E-Contenidos (Pedro Aparicio). No es VIP; prioridad 500; con mantenimiento; si cae, no es urgencia (Z4 Servers).
- WordPress 6.7.12 (30-dic, visto desde fuera saltando la caché). Tema Typo con la licencia caducada.
- **No mover esta web de IONOS:** «en todo caso preguntar a Carlos por temas legales. DO no es una opción» (Z4 Servers → Webs).

## Documentos
- [HZ442](https://docs.google.com/document/d/1lXn39W7T_LcFVA5L92khOAHR-tXANR3oDIxkwaVSZbE/edit): servidor.
- [EC parte 1](https://docs.google.com/document/d/1xqxar3G_7XuGCvobxpn5U7JBUu7KJaZaT4PVoxu3uDk/edit) → «Proyecto El Correo Del Orinoco»: historial y «Antes de actualizar».

## Servidor y acceso
- IONOS VPS M (2 vCore, 2 GB, 80 GB), 82.223.1.156, puerto 22400, Ubuntu 20.04, z4stack antiguo, Cloudflare delante.
- **Alta de Claude preparada el 30-dic-2026, sin hacer:** falta que Carlos la lance. Paquete en `~/work/agent-hz498/20261230-0335-cornersalud-parche/orinoco-alta/`.
- Copias: Akeeba a Drive y ManageWP diaria (documentos; sin comprobar).

## Ojo
- **El disco se llena:** 100 % el 18-feb-2025 (dejó vacío `wp-config.php`) y el 22-dic-2025; mirarlo antes de escribir nada.
- El «safe update» de ManageWP del 22-dic-2025 rompió los enlaces de las noticias y se restauró entero. Los plugins de AIT no se actualizan.
- Yago entraba con usuario propio y sudo: comprobar si sigue, y si está el de Maka, y proponer la baja.
- Z4 Servers → «Webs» da como último mantenimiento el 3-sep-2024; en EC parte 1 hay uno de Maka del 22-dic-2025.

## Qué no tocar
- Producción: nada que cambie sin OK de Carlos.
