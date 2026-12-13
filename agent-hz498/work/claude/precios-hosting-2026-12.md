# Precios y límites oficiales de hosting (12 y 13-dic-2026)

Cifras sacadas de páginas oficiales el 12-dic-2026 (noche; subagente de la sesión «plataforma de hosting»; JSON y HTML de las propias páginas de precios). «calc.» = precio por hora × 730. Contexto y decisiones: `pendientes.md` → «Plataforma de hosting para todas las webs».

## Lo que decide
- **Límites de cuenta:** Amazon EC2, 5 vCPU on-demand por región por defecto (2 máquinas de 2 vCPU). DigitalOcean: **la cuenta de Z4 está en el nivel 5** (captura de Carlos, 13-dic): 100 droplets, hoy 6; nunca más de 10 creaciones a la vez. Hetzner: no amplía hasta un mes de antigüedad y la primera factura; restringió las altas de clientes nuevos del 26-jun al 27-nov-2026 ([incidente](https://status.hetzner.com/incident/0a75c7ae-3377-41dc-aabe-601063724d24)). OVH Public Cloud: se amplía al momento comprando crédito por tramos. Google: cuota sin publicar.
- **Recuperación automática ante avería:** Google, rearranque en «typically 3 minutes», «up to 5.5» ([doc](https://docs.cloud.google.com/compute/docs/instances/host-maintenance-overview)). Amazon, «simplified automatic recovery» activada por defecto en T3 y T4g, sin tiempo publicado ([doc](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-configuration-recovery.html)). DigitalOcean y Hetzner: migración en caliente ante avisos de hardware; nada documentado para una caída imprevista.
- **OVH VPS (capturas de Carlos, 13-dic):** sin permanencia obligatoria; 6 meses −5 %, 12 meses −15 %, se renueva sola. VPS-1 2027: 4,49 €/mes sin permanencia y 3,81 € con 12 meses (45,72 €/año), **solo en Australia, Canadá y Singapur**. En Europa (Alemania, Francia, Polonia, Reino Unido), desde VPS-2. Copia diaria «Automated Backup Standard» incluida.
- **RAM de z4stack** (z4studios-com-hz455, VPS de 4 GB, `free` y `ps` con `agent`, 13-dic): 1,3 GB en uso, 2,2 GB disponibles; mysqld ~741 MB, php-fpm ~497 MB, nginx ~24 MB.

## DigitalOcean (USD; impuestos según país) — [precios](https://www.digitalocean.com/pricing/droplets)
| Plan | vCPU/RAM/disco | $/mes |
|---|---|---|
| Basic s-1vcpu-2gb | 1 / 2 GB / 50 GB | 12 |
| Basic s-2vcpu-2gb | 2 / 2 GB / 60 GB | 18 |
| Basic s-2vcpu-4gb | 2 / 4 GB / 80 GB | 24 |
| Basic s-4vcpu-8gb | 4 / 8 GB / 160 GB | 48 |
| Premium s-2vcpu-4gb | 2 / 4 GB / 80 GB | 28 |
| Premium AMD s-2vcpu-8gb | 2 / 8 GB / 100 GB | 42 |
- Por segundo (mínimo 60 s), tope 672 h/mes; apagado se cobra. IPv4 0 $ «currently». Volumes 0,10 $/GiB ([doc](https://docs.digitalocean.com/products/volumes/details/pricing/)). Backups: semanal 20 %, diario 30 %, o por uso desde 0,01 $/GiB con frecuencia mínima de 4 h. Snapshots 0,06 $/GB. Spaces 5 $/mes con 250 GiB. Límites por nivel: [resource-limits](https://docs.digitalocean.com/platform/resource-limits/); máx. 10 creaciones a la vez ([limits](https://docs.digitalocean.com/products/droplets/details/limits/)).

## Hetzner Cloud (EUR sin IVA, IPv4 incluida) — [cost-optimized](https://www.hetzner.com/cloud/cost-optimized/), [regular](https://www.hetzner.com/cloud/regular-performance/)
| Plan | vCPU/RAM/NVMe | €/mes |
|---|---|---|
| CX23 | 2 / 4 GB / 40 GB | 5,99 |
| CX33 | 4 / 8 GB / 80 GB | 8,99 |
| CAX11 (Arm) | 2 / 4 GB / 40 GB | 6,49 |
| CPX22 | 2 / 4 GB / 80 GB | 19,99 (HEL1 16,99) |
| CPX32 | 4 / 8 GB / 160 GB | 35,99 (HEL1 30,49) |
- No hay planes CX/CAX de 2 GB. Las fichas salen «currently unavailable» en el HTML (sin verificar en consola). Volumes 0,0572 €/GB; snapshots 0,0143 €/GB; backups diarios, 7 copias (~20 %, deducido); Object Storage 6,49 €/mes con 1 TB. Límites por defecto sin publicar ([FAQ](https://docs.hetzner.com/cloud/servers/faq/)).

## OVH Public Cloud (EUR sin IVA) — [precios](https://www.ovhcloud.com/es-es/public-cloud/prices/)
| Instancia | vCPU/RAM/disco | €/mes |
|---|---|---|
| d2-2 | 1 / 2 GB / 25 GB | 5,71 |
| d2-4 | 2 / 4 GB / 50 GB | 11,44 |
| d2-8 | 4 / 8 GB / 50 GB | 20,6 |
| b3-8 | 2 / 8 GB / disco aparte | 37,38 calc. (31,77 con 12 meses) |
- Sin IPv4 por defecto: 1,97 €/mes. Block Storage 0,043 €/GB (High Speed 0,087). Object Storage 0,014 €/GiB, salida gratis. Cuotas: [guía](https://docs.ovhcloud.com/en/guides/public-cloud/cross-functional/increasing-public-cloud-quota).

## OVH VPS (EUR sin IVA) — [vps](https://www.ovhcloud.com/es-es/vps/), [opciones](https://www.ovhcloud.com/es-es/vps/options/)
| Plan | vCPU/RAM/NVMe | € «desde» (12 meses) |
|---|---|---|
| VPS-1 | 2 / 4 GB / 40 GB | 3,81 (4,49 sin permanencia; fuera de Europa) |
| VPS-2 | 4 / 8 GB / 75 GB | 7,21 |
| VPS-3 | 6 / 12 GB / 100 GB | 10,40 |
| VPS-4 | 8 / 24 GB / 200 GB | 19,96 |
- Disco adicional con triple réplica (no entra en la copia diaria): 100 GB 4,31 €, 200 GB 8,60 €, 500 GB 21,54 €, 1 TB 43,10 €. SLA 99,9 %.

## Google Compute Engine (USD) — [precios](https://cloud.google.com/products/compute/pricing/general-purpose)
| Máquina | Madrid $/mes | Bélgica $/mes |
|---|---|---|
| e2-small (2 GB) | 14,43 | 13,45 |
| e2-medium (4 GB) | 28,86 | 26,91 |
| e2-standard-2 (8 GB) | 57,73 | 53,81 |
- Disco balanced 0,12 $/GiB (Madrid), snapshot 0,059 $; Cloud Storage 0,023 $/GiB.

## AWS (USD) — [EC2](https://aws.amazon.com/ec2/pricing/on-demand/), [Lightsail](https://aws.amazon.com/lightsail/pricing/)
| Instancia | España $/mes calc. | París $/mes calc. |
|---|---|---|
| t4g.small (2 GB) | 13,43 | 13,72 |
| t4g.medium (4 GB) | 26,86 | 27,45 |
| t3.medium (4 GB) | 33,29 | 34,46 |
- gp3 0,088 $/GB (España); S3 0,023 $/GB; IPv4 ~3,65 $/mes. Cuota: [ec2-instance-quotas](https://docs.aws.amazon.com/ec2/latest/instancetypes/ec2-instance-quotas.html). Lightsail 2 GB 12 $, 4 GB 24 $ (con IPv4), cuota 20 instancias; recuperación automática no encontrada.

## Cloudflare R2 (USD) — [precios](https://developers.cloudflare.com/r2/pricing/)
- 0,015 $/GB-mes, **0,0185 desde el 1-ene-2027** (altas nuevas; antiguas desde el 15-mar-2027). Salida gratis. Clase A 4,50 $/M, clase B 0,36 $/M.

## No encontrado o dudoso
- Tiempo de creación por API: nadie lo documenta con cifra.
- Hetzner: disponibilidad real («unavailable») y límites por defecto. DigitalOcean: qué pasa ante una caída imprevista del hipervisor. OVH Public Cloud: el mensual de d2 no cuadra con 730 × hora. Google: si E2 hace migración en caliente. Ningún proveedor en USD dice si el precio lleva IVA.
