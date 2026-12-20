# Claude Code: configuración y respaldo

Configuración de Claude Code de Z4 Studios y copia de lo que no se puede perder si el servidor de Claude se formatea.

## Servidores

Listado oficial de todos los servidores de Z4: [Z4 Servers](https://docs.google.com/spreadsheets/d/1HcJSjMk8ttA0_Su0g0HFMiUR6ueIJkV5aAyrGouEA7g/edit?gid=0#gid=0). Desde el 6-dic-2026 Claude solo está instalado en **`agent-hz498`** (un solo cerebro: `vps-0d79ec17.vps.ovh.net`, 54.38.78.60, usuario `agent`, SSH en el puerto 22498) y entra en los demás por SSH con certificados de la CA de Carlos. Proyectos (carpeta del repo → ruta): `agent-hz498/proyectos.txt`. Las copias de cuando staging y foros tenían Claude se borraron el 7-dic-2026 (commit «bf79367») y sus scripts de traspaso, cierre y vigilancia el 14-dic-2026; todo sigue en el historial de git.

**Servidor nuevo para Claude** (que Claude entre en él): [Protocolo de alta de servidores](https://docs.google.com/document/d/1D6YHZltvRB799abeK1seFcOSpnzEvn4syi4x-4xlu-0/edit) + `agent-hz498/scripts/z4-alta-servidor.sh`; después, carpeta `~/work/<servidor>/` con su CLAUDE.md y `.claude/`, y una línea en `agent-hz498/proyectos.txt`.

## Qué hay en el repo

| En el repo | Original en el servidor | Qué es |
|---|---|---|
| `global/CLAUDE.md` | `~/.claude/CLAUDE.md` | Instrucciones personales, comunes a todos los proyectos |
| `global/settings.json` | `~/.claude/settings.json` | Ajustes de Claude Code, como `cleanupPeriodDays` |
| `scripts/` | | Scripts comunes (`z4-gdocs-entrada.py`, `z4-coste-claude.py`) |
| `<servidor>/proyectos.txt` | | Proyectos del servidor: una línea `<carpeta> <ruta>` por proyecto; con `* <base>`, cada subcarpeta de `<base>` con CLAUDE.md, `.claude/*.md` o memoria entra sola (`scripts/z4_proyectos.py`, 20-dic-2026) |
| `<servidor>/<carpeta>/CLAUDE.md` | `<ruta>/CLAUDE.md` | Instrucciones del proyecto |
| `<servidor>/<carpeta>/claude/` | `<ruta>/.claude/*.md` | Estado del proyecto: hechos, pendientes y demás ficheros de trabajo |
| `<servidor>/<carpeta>/memory/` | `~/.claude/projects/<ruta con / → ->/memory/` | Memoria automática del proyecto (`/home/agent/work` → `-home-agent-work`) |
| `agent-hz498/scripts/` | Donde diga su cabecera | Scripts de Claude (altas de servidores y usuarios, CA, vigías y sus `.service`/`.timer`, auditd…). Es la copia de referencia; dónde está instalado y cómo quitarlo va en su cabecera |
| `agent-hz498/scripts/mac/` | Mac de Carlos | `z4-firma.sh` (firma de certificados con la CA del Mac) |
| `agent-hz498/ca/` | `/etc/ssh/z4-ca-usuarios.pub` de cada servidor | Claves públicas de las CA de Carlos (`z4-ca-usuarios.pub` lleva las dos: Mac y fichero) |
| `agent-hz498/telegram/` | `/usr/local/bin`, `/usr/local/lib/z4-telegram`, `/opt/z4-telegram` | Bot de Telegram (centralita y tareas); se instala con `instalar.sh` (su README) |
| `agent-hz498/sistema/` | `~/.config/systemd/user/claude-rc.service`, `/etc/claude-code/managed-settings.json` | Remote Control como servicio y ajustes gestionados de Claude Code (versionados el 14-dic-2026 para la mudanza a agent-hz511) |
| `agent-hz498/croquis/` | | Fuentes SVG de los croquis de Agentes IA |
| `sync.sh` | | Sincroniza el servidor con el repo (apartado 2) |
| `.servidor` | | Nombre clave de este servidor. Es local: no está en git |

**Las conversaciones no van en este repo.** Están en texto plano y contienen secretos. Si quieres guardar alguna, expórtala (apartado 3).

`~/.claude/.credentials.json` (el token de sesión de Claude) **no se copia nunca** a ningún sitio.

**Seguridad:** solo agent-hz498 tiene deploy key, con escritura en el repo entero. Aquí no van secretos, y conviene leer el diff de `sync.sh` antes de aceptar cambios en `global/`.

---

## 1. Que las conversaciones no caduquen

Claude Code guarda cada conversación en `~/.claude/projects/<proyecto>/<ID>.jsonl` y, **por defecto, la borra a los 30 días sin avisar**.
La opción `cleanupPeriodDays` cambia ese plazo. No admite "nunca": el mínimo es 1 y el 0 da error. Por eso se pone 36500 días (100 años).
La memoria (`projects/<proyecto>/memory/`) no se borra nunca, con o sin este ajuste.

Fuentes: https://code.claude.com/docs/en/settings-reference y https://code.claude.com/docs/en/claude-directory

Para aplicarlo (necesita `jq`; crea una copia de seguridad antes de tocar nada):

```bash
f=~/.claude/settings.json
mkdir -p ~/.claude
[ -f "$f" ] || echo '{}' > "$f"
cp -p "$f" "$f-bck-$(date +%Y%m%d)"
jq '.cleanupPeriodDays = 36500' "$f" > "$f.tmp" && cat "$f.tmp" > "$f" && rm "$f.tmp"
jq . "$f"
```

Las conversaciones crecen sin límite, así que conviene vigilar el espacio y borrar a mano lo que sobre:

```bash
du -sh ~/.claude/projects/*                                   # espacio por proyecto
ID=<id-de-la-conversacion>
rm -i ~/.claude/projects/-home-agent-work/"$ID".jsonl         # la conversación
rm -ri ~/.claude/projects/-home-agent-work/"$ID"              # sus subagentes y resultados, si la carpeta existe
```

Para deshacer el ajuste: `cp -p ~/.claude/settings.json-bck-AAAAMMDD ~/.claude/settings.json`

---

## 2. Sincronizar con `sync.sh`

```bash
~/claude-config/sync.sh --trozos                                      # lista los cambios sin subir, con su código
~/claude-config/sync.sh --si "docs: qué ha cambiado" --trozos a1b2,c3d4  # sube solo esos (lo normal)
~/claude-config/sync.sh --pendientes "docs: pendientes" --trozos a1b2  # solo trozos de un .claude/pendientes.md:
                                                                      # sin OK de Carlos (18-dic-2026); rechaza los demás
                                                                      # y se para si lleva una hora de hoy posterior a ahora
                                                                      # (--hora-futura-ok si es un plazo de hoy; 19-dic-2026)

~/claude-config/sync.sh                                               # enseña todo lo que cambiaría, con su huella
~/claude-config/sync.sh --si "docs: qué ha cambiado" --huella <h>     # lo aplica y lo sube todo junto
```

**Por trozos (desde el 17-dic-2026):** cada sesión sube solo lo suyo aunque otras tengan cambios a medias en los mismos ficheros. Un trozo es un grupo de líneas cambiadas; su código sale del contenido, así que no cambia si otra sesión escribe en otro sitio, y si alguien toca esas líneas no se sube nada. `--commits <hash>` sube además esos commits de código. Dos cambios en líneas pegadas cuentan como un solo trozo: para subir solo las tuyas, `--trozos <código>:1+3` (contadas entre sus líneas «+»); si el trozo también quita líneas, cada «+» se empareja por parecido con la «-» que sustituye y la lista lo enseña («para :N: …»; 19-dic-2026). La lista avisa también de fechas y horas futuras (una hora detrás de la fecha de hoy). Lo hace `scripts/z4_trozos.py`, sin tocar los ficheros del servidor. Pruebas: `scripts/z4_trozos_prueba.sh`. La subida de todo junto queda para fusionar cambios de otro servidor o restaurar uno reinstalado.

Qué hace la de todo junto:

- **`global/`** (común): fusiona a tres bandas (`git merge-file`) la versión del servidor, la del repo y la de la última sincronización, guardada en `.git/z4-base/`. Si cambian la misma línea, avisa de conflicto, enseña el diff y no toca nada. Se resuelve a mano: se edita `~/.claude/CLAUDE.md` y se vuelve a ejecutar.
- **`<servidor>/`**: copia el CLAUDE.md, los `.claude/*.md` y la memoria de cada proyecto de `proyectos.txt` al repo. Si en el servidor faltan (servidor reinstalado), los restaura desde el repo.
- Antes de empezar, `git pull --rebase`. Si el push se rechaza porque llegó algo entretanto, otra vez `pull --rebase` y push.
- No toca los cambios sin commit de otras sesiones (los enseña y los deja).

La primera vez en un servidor que ya tenía `~/.claude/CLAUDE.md` o `settings.json` distintos de los del repo no hay versión común con la que fusionar: enseña el diff y se para. Elige una versión, cópiala encima de la otra y vuelve a ejecutarlo.

### Acceso a GitHub (deploy key)

El repo es `git@github.com:jkarlosb/z4stack-claude-config.git` (privado). El servidor sube los cambios con una *deploy key*: una clave SSH que solo da acceso a este repo, así que no hace falta guardar en el servidor la cuenta personal de GitHub. GitHub no deja usar la misma deploy key en dos repos ni en dos servidores.
La clave está en `~/.ssh-deploy/z4stack-claude-config` (la misma que usaba foros-hz470). Se revoca borrándola en GitHub (Settings → Deploy keys).

Para crearla en un servidor nuevo:

```bash
D=~/.ssh-deploy
mkdir -m 700 "$D"
ssh-keygen -q -t ed25519 -f "$D/z4stack-claude-config" -N "" -C "$(hostname) deploy key z4stack-claude-config"
ssh-keyscan -t ed25519 github.com 2>/dev/null > "$D/known_hosts"
ssh-keygen -lf "$D/known_hosts"   # debe salir SHA256:+DiY3wvvV6TuJJhbpZisF/zLDA0zPMSvHdkr4UvCOqU
cat "$D/z4stack-claude-config.pub"
```

Comprueba la huella en https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints.
Después añade la clave pública en https://github.com/jkarlosb/z4stack-claude-config/settings/keys, con el nombre clave del servidor y la opción **Allow write access** marcada.

---

## 3. Exportar una conversación concreta

Sirve para protegerla de un borrado accidental o para poder leerla con el servidor apagado.

### Buscar el ID (en el servidor)

Lista las conversaciones de `~/work` (en otro proyecto, cambia la carpeta), de la más reciente a la más antigua, con fecha, tamaño y el primer mensaje:

```bash
# shellcheck disable=SC2045  # los nombres son IDs sin espacios; ls -t ordena por fecha
cd ~/.claude/projects/-home-agent-work && for f in $(ls -t ./*.jsonl); do
  printf '%s  %s  %5s  ' "$(basename "$f" .jsonl)" "$(date -r "$f" '+%F %R')" "$(du -h "$f" | cut -f1)"
  jq -r 'select(.type=="user" and (.isMeta|not)) | .message.content
    | if type=="string" then . else (map(select(.type=="text").text)|join(" ")) end
    | select(length>0 and (startswith("<")|not) and (startswith("[Image")|not)
             and (startswith("This session is being continued")|not))' "$f" 2>/dev/null \
    | head -1 | tr '\n' ' ' | cut -c1-60
  echo
done
```

Cada conversación es `<ID>.jsonl`. Si usó subagentes o guardó resultados largos, además tiene una carpeta `<ID>/`. Exporta las dos.

### Descargarla a tu ordenador con scp

Desde tu Mac, con tu alias SSH de agent-hz498:

```bash
ID=<id-de-la-conversacion>
scp <alias-de-agent-hz498>:".claude/projects/-home-agent-work/$ID.jsonl" .
scp -r <alias-de-agent-hz498>:".claude/projects/-home-agent-work/$ID" .   # solo si existe la carpeta
```

### Volver a abrir una conversación exportada

*(Deducido, sin probar.)* Copia `<ID>.jsonl`, y su carpeta si la tiene, a `~/.claude/projects/-home-agent-work/` y ejecuta `claude --resume` desde `~/work`.

---

## 4. Reinstalar el cerebro (p. ej. mudanza de agent-hz498 a agent-hz511)

Todo como el usuario `agent`, no como root. Plan de la mudanza y contingencia: `~/work/.claude/pendientes.md` → «Contingencia y mudanza a agent-hz511».

```bash
S=agent-hz511; CARPETA=work; PROYECTO=/home/agent/work

# 0. Claude Code necesita SSE4.2. En una VM con CPU genérica (kvm64), cambia antes el tipo de CPU
grep -qw sse4_2 /proc/cpuinfo || echo "FALTA SSE4.2: cambia el tipo de CPU de la VM (p. ej. x86-64-v2-AES) antes de instalar Claude Code"

# 1. Dependencias
sudo apt-get update
sudo apt install -y git tmux rsync curl jq

# 2. Claude Code (instalador oficial, canal estable). Queda en ~/.local/bin/claude
curl -fsSL https://claude.ai/install.sh | bash -s stable
export PATH="$HOME/.local/bin:$PATH"   # en los siguientes inicios de sesión lo pone ~/.profile
claude --version && claude doctor

# 3. Login con la cuenta de claude.ai. Remote Control no funciona con API key ni con setup-token.
#    Por SSH: copia la URL que muestra, ábrela en tu navegador y pega el código.
claude auth login
```

4. Deploy key: apartado 2, «Acceso a GitHub». Añádela en GitHub antes de seguir.

```bash
# 5. Clonar y registrar el servidor
R=~/claude-config
SSHCMD="ssh -i ~/.ssh-deploy/z4stack-claude-config -o IdentitiesOnly=yes -o UserKnownHostsFile=~/.ssh-deploy/known_hosts"
GIT_SSH_COMMAND="$SSHCMD" git clone git@github.com:jkarlosb/z4stack-claude-config.git "$R"
git -C "$R" config core.sshCommand "$SSHCMD"
git config --global user.name >/dev/null || git config --global user.name "Carlos"
git config --global user.email >/dev/null || git config --global user.email "carlos.b@z4studios.com"
#    Para recuperar los proyectos de agent-hz498 tal cual, .servidor = agent-hz498 (sync.sh lee esa carpeta).
#    Si el servidor nuevo va a tener su propia carpeta en el repo, otro nombre y su proyectos.txt.
echo agent-hz498 > "$R/.servidor"
mkdir -p "$PROYECTO"

# 6. Instalar el CLAUDE.md global y settings.json, y restaurar los proyectos
"$R/sync.sh"
"$R/sync.sh" --si "chore($S): primera sincronización"

# 7. Ajustes gestionados (hooks, sin bypass): ver agent-hz498/sistema/ y el instalador del hook de contexto
sudo install -D -o root -g root -m 644 "$R/agent-hz498/sistema/managed-settings.json" /etc/claude-code/managed-settings.json
#    z4-aviso-contexto: agent-hz498/scripts/z4-instala-aviso-contexto.sh
#    z4-encargo-duplicado: agent-hz498/scripts/z4-instala-encargo-duplicado.sh (pruebas: z4-encargo-duplicado-prueba.sh)

# 8. Confiar en la carpeta del proyecto (pregunta «Trust …?» → sí) y activar Remote Control
#    («Enable Remote Control?» → y). Sal de cada uno con Ctrl-C o /exit.
cd "$PROYECTO" && claude
cd "$PROYECTO" && claude remote-control

# 9. Remote Control como servicio (la unidad real, versionada); revisa su WorkingDirectory y su prefijo
mkdir -p ~/.config/systemd/user
cp "$R/agent-hz498/sistema/claude-rc.service" ~/.config/systemd/user/
sudo loginctl enable-linger "$USER"     # que los servicios del usuario corran sin sesión abierta
systemctl --user daemon-reload
systemctl --user enable --now claude-rc
systemctl --user status claude-rc --no-pager
```

10. Lo demás de agent-hz498: bot de Telegram (`agent-hz498/telegram/README.md`, `sudo ./instalar.sh`), vigías (`agent-hz498/scripts/z4-*-vigia` en `~/.local/bin` con su `.service`/`.timer` en `~/.config/systemd/user/` y su configuración en `~/.config/`, que no está en el repo), `~/.ssh` con llaves y certificados (se piden de nuevo: solo valen desde la IP de agent-hz498) y los secretos de `~/.config/z4/` (los escribe Carlos, global H).

Notas:

- **No uses como proyecto el directorio home del usuario:** Remote Control no guarda la confianza en el home, y sin ella el servicio falla con `Workspace not trusted` (documentación de Remote Control).
- Para ver la consola de Remote Control: `tmux -L claude-rc attach -t rc` (sal con `Ctrl-b d`). Para pararlo: `systemctl --user stop claude-rc`. Para quitarlo: `systemctl --user disable --now claude-rc && rm ~/.config/systemd/user/claude-rc.service`.
- Fuentes: https://code.claude.com/docs/en/setup, https://code.claude.com/docs/en/authentication y https://code.claude.com/docs/en/remote-control
