---
name: z4-probar-scripts
description: Cómo probar un script de Z4 antes de darlo por bueno cuando corre como root, por cron o por un temporizador (copias, vigías, avisos, instaladores) - órdenes externas simuladas, salida y traps, y varias ejecuciones seguidas si depende de las anteriores (copias incrementales, retención, «la última», ficheros de estado). Úsala antes de escribir o cambiar un script así, y siempre antes de decir que está probado o de pedir a Carlos que lo instale.
---

# Probar un script que corre como root o por cron
`bash -n` y `shellcheck` son el mínimo (global, sección I): no ven lo de abajo. No hay protocolo de Drive para esto (buscado el 22-dic-2026); los scripts de Claude se documentan en [Agentes IA → Scripts](https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit?tab=t.0#heading=h.ansbqkcqtxd3).

1. **Órdenes externas simuladas.** Cargar el script con `source` (tiene que ejecutar solo si se lanza: `if [ "${BASH_SOURCE[0]}" = "$0" ]; then principal "$@"; fi`) y sustituir lo que sale fuera (restic contra Drive, rclone, ssh, Telegram, `runuser`, `logger`) por funciones falsas. Lo que se pueda usar de verdad en local, de verdad: un repo de restic de prueba en el scratchpad enseña fallos que un restic falso no.
2. **También al salir:** que termine bien, que corra el `trap EXIT` y que no deje carpetas temporales. (20-dic-2026: `z4-backup-cerebro` pasó shellcheck y habría acabado cada copia con «unbound variable».)
3. **Si una ejecución depende de las anteriores** (copias incrementales, retención, «la última», un fichero de estado): **al menos tres ejecuciones seguidas**, como en el uso real, con sus rutas temporales y cambiando algún dato entre una y otra. Mirar el resultado de cada una y no solo que no falle. La retención, con un límite menor que el número de ejecuciones, para ver que borra. (22-dic-2026: el aviso de tamaño de `z4-backup-cerebro` se probó con una sola copia; medía la primera y no la última, y la retención no borraba nunca.)
4. **Los casos malos:** una orden que falla, una salida vacía y que ya haya otra en marcha. El aviso tiene que saltar cuando toca y callar cuando no.
5. **Si se arregla un fallo,** la misma prueba con la versión vieja (tiene que fallar) y con la nueva.
6. **Al contarlo:** qué se ha probado, con cuántas ejecuciones y qué no cubre (p. ej. Drive de verdad).

Para instalarlo: «Congelar antes de revisar» y «sudo, nunca dentro de un script» (global, sección H).

Ejemplo (`z4-backup-cerebro.sh`, 22-dic-2026): restic de verdad con un repo local y lo demás simulado. `$S` es una carpeta del scratchpad con `script.sh` (copia del script con la ruta del lock cambiada a `$S/lock`), `datos/`, `git/` (repo con un commit) y `cfg/` (`restic.pass` y `rclone.conf` con cualquier texto):
```bash
export S RESTIC_PASSWORD=prueba RESTIC_CACHE_DIR="$S/cache"; restic init -q -r "$S/repo"
for i in 1 2 3; do
  echo "cambio $i" >> "$S/datos/pequeno"
  bash -c '. "$S/script.sh"
    DIR=$S/cfg; REPO_GIT=$S/git; RUTAS=("$S/datos"); EXCLUYE=(/nada); RETENCION=(--keep-last 2)
    rs() { restic -q -r "$S/repo" "$@"; }; id() { echo 0; }; runuser() { shift 3; "$@"; }
    logger() { if [ $# -gt 2 ]; then echo "LOG: ${*:3}"; else cat >/dev/null; fi; }; avisa() { echo "AVISO: $1"; }
    principal'; echo "rc=$?"; sleep 1
done
restic -r "$S/repo" snapshots --json | jq -r '.[] | "\(.short_id) padre=\(.parent // "-") nuevo=\(.summary.data_added_packed)"'
```
