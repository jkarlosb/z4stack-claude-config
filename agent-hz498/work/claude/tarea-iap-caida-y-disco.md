# Tarea: caída de IAP del 23-dic, git de IAP, rotación de registros y disco de z4studios

- Chat: «Caída IAP en nuevo server · 39ec675c», https://claude.ai/code/session_01RiKWLiabgWPi64EC53tUAM, `claude --resume 39ec675c-f0b1-5dd7-8d98-ca9314d12622`
- Actualizado: 24-dic-2026, 03:34. Último «Qué necesito de ti» usado: [6].
- Protocolos: [Rotación de logs Docker con Logrotate](https://docs.google.com/document/d/1nUK7ffkCy-NJvLrNoJP52oKAIm9k4D0oITYLZ_zRiVM/edit); disco: [Servidores & Cloud → «Qué hacer cuando se llena el espacio de almacenamiento»](https://docs.google.com/document/d/1c64ouibsUl_8E22v87xhRqrzJJCd4kXi2la2x2qiY_w/edit#heading=h.4jn50vfwrwlt), que enlaza [Docker → «Liberar espacio en disco»](https://docs.google.com/document/d/1P2nyaOeTOyYdoZkWW4enKdfnaLuentieLi5REVnnitY/edit#heading=h.oxbjxx5ngpys). Skills: `z4-incidente`, `z4-probar-scripts`; de disco no hay (propuesta a Carlos en [6]).

## Objetivo y alcance
Cerrar los cabos de la caída (push de IAP, rotación) y decir a Carlos qué ocupa el disco de z4studios-com-hz455 y cómo liberar espacio.

## Aprobado por Carlos (24-dic)
- Llave del git solo para iap-hz512: «1. Hecho» (la creó él, con frase).
- Plan de rotación de `nginx_access.log`: «2. Ok» (primero staging, después z4studios-com-hz455).
- Disco de z4studios: «mira qué ocupa el disco […], sin borrar nada». Solo medir y proponer.
- «No pises lo de otra sesión, que está tocando tb por ahi.»

## Hecho
- Caída arreglada y documentada: pendientes → «Caída del 23-dic-2026».
- **Llave (03:25):** dada de alta en el git de resources-hz458 sin reiniciar el contenedor; deshacer: `/root/z4-copias/20261224-git-llave-iap/DESHACER.txt`. El git responde «Server accepts key» desde iap-hz512.
- **Rotación probada en staging-hz499 (03:26-03:31)** con ficheros de prueba; carpeta y contenedor de prueba, borrados. Si `z4logs.conf` no es de root (lo que pasa tras un `git pull` de akuario) o es 664, logrotate lo ignora con código 0. 8 rotaciones: bien. 2,4 GB: 16 s y otros 2,4 GB ocupados mientras tanto; con `delaycompress` no libera hasta la segunda. Apuntado en el protocolo de rotación (sugerencia, apartado 3).
- **Disco de z4studios-com-hz455, lo medido sin root (03:24-03:32):** 63 de 78 GB (82 %), 15 libres. `/var/log/journal` 4,2 GB (del 11-2026 al 24-dic, ~110 MB/día en diciembre, sin límite puesto; `journald.conf` sin nada); `/usr` 1,9; `/var/lib` 1,2 sin Docker. `/z4` y Docker, sin medir (root). Última medida por partes, 2-dic antes de restaurar: `/z4/web/data` 16 GB, updraft 11, Docker 11, `/z4/backups` 5,5, registros web 2,6. `/etc/cron.d` no tiene `z4-alerta-disco`.
- `nginx_access.log` crece ~1,4 MB/día de media (2,4 GB desde may-2022): 1 GB tarda unos dos años.

## Siguiente paso exacto
1. Con `root-z4studios` firmado: medir `/z4`, `/var/lib/docker` (`docker system df`), `updraft`, binlogs, caché, `/root`, `/home` y quién llena el journal. Solo lectura. No leer entero `nginx_access.log`.
2. Tabla para Carlos: qué se puede quitar, cuánto libera, si hay copia fuera y cómo se deshace. Nada se borra sin su OK. **UpdraftPlus de z4studios no tiene copia en Drive.**
3. Rotación en z4studios-com-hz455 según lo que conteste (rotación entera o comprimir una vez).
4. Documentar en Sysadmin Z4 y, con OK, el protocolo de espacio y su skill.
5. Cuando Carlos haga el push: marcarlo en la entrada de iap-hz512 (Pendiente y Resumen), pendientes y ficha de Telegram.

## Espera a Carlos ([6])
Push de IAP; firma de `root-z4studios`; aceptar las sugerencias del 6, 8 y 9-dic en el doc «Servidor resources» (bloquean la entrada de la llave: «Permission denied»); rotación o compresión única; protocolo y skill de espacio, y qué manda sobre `docker system prune`.

## Entrada lista para «Servidor resources» (va arriba del Historial)
24/12/2026 (Carlos) - Llave de iap-hz512 en el git. Motivo: publicar la rama de IAP desde su propio servidor; akuario no tenía allí llave del git. Cambio (03:25): llave «z4-git-iap-hz512» (ED25519, con frase; SHA256:OZs2+PJoggvcwfL1oSMHMEwaMsdNL0WB8vD0IY1/PQ8) en `/home/git/keys/z4-git-iap-hz512.pub`, que git-server lee al arrancar, y en su `authorized_keys`, sin reiniciarlo. Las dos anteriores, iguales. Comprobado: «Server accepts key». Alcance: lee y escribe en todos los repositorios, como las otras dos. Deshacer: `/root/z4-copias/20261224-git-llave-iap/DESHACER.txt`. Enlace a la entrada del 24-dic de iap-hz512.
