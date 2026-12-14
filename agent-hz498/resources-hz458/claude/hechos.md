# Hechos comprobados de resources-hz458

- **7-dic-2026, secretos legibles por cualquier usuario, cerrados** (`chmod o-r`, 13 ficheros, copia de los modos en `/root/z4-permisos-20261207.txt`). Quién los lee: el `node` de `/backend` (matrículas) corre como uid 1001 = `macconian` y gid 27 = `sudo`, y lee `/source/backend/4431887_identity.pem` (`readFileSync`, en `src/graphql/resolvers/vehicle.ts`): no cambiar el dueño de ese fichero ni de los `.env` (`macconian:sudo`). `/home/nginx` no lo monta ningún contenedor.
- **Contenedores (7-dic):** backend, certs, chatgpt_telegram_bot, cron-akeeba_2, db, git-server, gitweb, mongo, mongo-express, nginx-gen, server, sftp-server. Disco `/`: 29 GB, 77 %.
- `akuario` está en `docker` y en `sudo` (con contraseña). `macconian` (Maka) bloqueado el 8-dic con `z4-bloquea-usuario.sh` (el `node` de matrículas corre con su uid; que siga igual tras el bloqueo es deducido, sin comprobar).
- El servidor git (`git.cookinapps.com` = `resources.z4studios.com` = `hz401.z4st.com`, puerto 22922; gitweb en el 22923) tiene la huella ED25519 `Y7yamP…`.
