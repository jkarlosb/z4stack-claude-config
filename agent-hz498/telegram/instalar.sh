#!/bin/bash
# Instala o actualiza el bot de Telegram de Z4 en agent-hz498 desde este repo (idempotente).
# Uso: sudo ./instalar.sh [--pisar-centralita]     Deshacer: ver README.md
set -euo pipefail
cd "$(dirname "$0")"
[ "$(id -u)" = 0 ] || { echo "Ejecutar como root" >&2; exit 1; }

# La centralita puede cambiar su propio CLAUDE.md (reglas que le dan en el chat). Si lo ha hecho desde la última
# instalación, se para antes de tocar nada: primero esos cambios al repo (centralita/CLAUDE.md), luego se instala.
# Referencia: la copia de la última instalación; si aún no la hay, el fichero del repo.
CENTRALITA_MD=/home/telegram_agent/trabajo/CLAUDE.md
CENTRALITA_REF=/usr/local/lib/z4-telegram/centralita-CLAUDE.md.instalado
[ -f "$CENTRALITA_REF" ] && ref=$CENTRALITA_REF || ref=centralita/CLAUDE.md
if [ -f "$CENTRALITA_MD" ] && ! cmp -s "$ref" "$CENTRALITA_MD" && [ "${1:-}" != "--pisar-centralita" ]; then
  echo "!! La centralita ha cambiado su CLAUDE.md desde la última instalación (cambios suyos, marcados con >):" >&2
  diff "$ref" "$CENTRALITA_MD" >&2 || true
  echo "Pásalos a centralita/CLAUDE.md, commit y vuelve a instalar. Si sobran: sudo ./instalar.sh --pisar-centralita" >&2
  exit 1
fi
PLUGIN_COMMIT=c089d18a459b7dbe7f9bef0b72051eff412c5f80   # claude-plugins-official, telegram 0.0.7
SERVER_SHA=d902d7195a527b579b889cfdbf251fc24fd224a68e319ac6b7c3b691515c3458
LOCK_SHA=39eac7ce248c09f338abcb6f682137ae4bf0dce19672b1c9be2fb7eb16bfcbe2
BUN_VERSION=1.4.5
BUN_ZIP_SHA=94559b3b528995a49452f9f2404cec74f2efd7d06e0a000a8cd214b02c3666eb
WHISPER_COMMIT=5359861c739e955e79d9a303bcbc70fb988958b1   # huggingface.co/ggerganov/whisper.cpp (modelos)
WHISPER_SHA=1be3a9b2063867b937e64e2ec7483364a79917e157fa98c5d94b5c1fffea987b   # ggml-small.bin

echo "== Usuarios y grupos"
getent group z4bandeja >/dev/null || groupadd z4bandeja
id telegram_agent >/dev/null 2>&1 || useradd -m -s /bin/bash -c 'Bot de Telegram de Z4 (centralita)' telegram_agent
passwd -l telegram_agent >/dev/null
id tg_puerta >/dev/null 2>&1 || useradd -r -M -d /var/lib/z4-telegram -s /usr/sbin/nologin -c 'Puerta de Telegram (token y lista de acceso)' tg_puerta
for u in agent telegram_agent tg_puerta; do usermod -aG z4bandeja "$u"; done

echo "== Carpetas"
install -d -m 2770 -o root -g z4bandeja /srv/z4-bandeja
install -d -m 750 -o root -g root /etc/z4
# Estado de la puerta: root:tg_puerta con sticky (tg_puerta escribe bot.pid y fotos, pero no puede borrar ni cambiar
# el token ni la lista); los demás solo pueden atravesarla para leer las fotos de inbox.
install -d -m 1771 -o root -g tg_puerta /var/lib/z4-telegram
install -d -m 750 -o tg_puerta -g z4bandeja /var/lib/z4-telegram/inbox
# Aprobar permisos por Telegram (18-dic-2026): peticiones (<id>.pend) y veredictos (<id>.veredicto). Solo tg_puerta:
# los escribe la puerta al pulsar Carlos y los lee z4-permiso; agent no puede fabricar un veredicto.
install -d -m 700 -o tg_puerta -g tg_puerta /var/lib/z4-telegram/permisos

echo "== Token y lista de acceso"
[ -s /etc/z4/telegram-bot.env ] || { echo "Falta /etc/z4/telegram-bot.env (TELEGRAM_BOT_TOKEN=…)" >&2; exit 1; }
chown root:root /etc/z4/telegram-bot.env; chmod 600 /etc/z4/telegram-bot.env
install -m 640 -o root -g tg_puerta /etc/z4/telegram-bot.env /var/lib/z4-telegram/.env
jq -e '.dmPolicy and (.allowFrom|type=="array") and (.groups|type=="object")' access.json >/dev/null
install -m 640 -o root -g tg_puerta access.json /var/lib/z4-telegram/access.json
# Icono de los temas cerrados (10-dic-2026): 🏁 «terminado», custom_emoji_id de getForumTopicIconStickers. Un bot solo
# puede usar esos 112 (⛔ y 🚫 dan PREMIUM_ACCOUNT_REQUIRED). La puerta lo lee al cerrar cada tema: cambiarlo no pide reiniciar.
install -m 640 -o root -g tg_puerta z4-icono-cerrado /var/lib/z4-telegram/z4-icono-cerrado

echo "== Bun $BUN_VERSION (fijo, con suma comprobada)"
if [ "$(/opt/z4-telegram/bun --version 2>/dev/null)" != "$BUN_VERSION" ]; then
  t=$(mktemp -d)
  curl -fsSL -o "$t/bun.zip" "https://github.com/oven-sh/bun/releases/download/bun-v$BUN_VERSION/bun-linux-x64.zip"
  echo "$BUN_ZIP_SHA  $t/bun.zip" | sha256sum -c --quiet -
  python3 -I -m zipfile -e "$t/bun.zip" "$t/x"
  install -d -m 755 /opt/z4-telegram
  install -m 755 "$t/x/bun-linux-x64/bun" /opt/z4-telegram/bun
  rm -rf "$t"
fi

echo "== Plugin de Telegram, commit fijo y parche z4-plugin"
# z4-plugin.patch: avisa (journald y privado a Carlos) si meten o sacan al bot de un chat o un grupo pasa a supergrupo,
# y pasa a la centralita a qué mensaje se responde (para saber de qué tarea se habla).
# Temas (9-dic-2026): pasa el tema de cada mensaje (thread_id), añade thread_id a reply y las herramientas crear_tema y cerrar_tema (🏁 al cerrar; abiertos siempre con 🔥 desde el 17-dic-2026);
# reabrir_tema (10-dic-2026) lo deshace al retomar una tarea cerrada.
# Los avisos de permiso van en español, con el resumen de la centralita y la orden en corto (no solo la herramienta).
# Se aplica después de comprobar la suma del original; la carpeta lleva la suma del parche, así que cambiarlo reinstala.
dest=/opt/z4-telegram/plugin-$PLUGIN_COMMIT-z4-$(sha256sum z4-plugin.patch | cut -c1-12)
if [ ! -f "$dest/server.ts" ]; then
  t=$(mktemp -d)
  git -C "$t" init -q
  git -C "$t" fetch -q --depth 1 https://github.com/anthropics/claude-plugins-official "$PLUGIN_COMMIT"
  git -C "$t" checkout -q FETCH_HEAD -- external_plugins/telegram
  echo "$SERVER_SHA  $t/external_plugins/telegram/server.ts" | sha256sum -c --quiet -
  echo "$LOCK_SHA  $t/external_plugins/telegram/bun.lock" | sha256sum -c --quiet -
  patch -s -p1 --forward --no-backup-if-mismatch -d "$t/external_plugins/telegram" < z4-plugin.patch
  (cd "$t/external_plugins/telegram" && BUN_INSTALL_CACHE_DIR="$t/cache" /opt/z4-telegram/bun install --frozen-lockfile --production --ignore-scripts --no-summary)
  rm -rf "$dest"; cp -a "$t/external_plugins/telegram" "$dest"; rm -rf "$t"
  chown -R root:root "$dest"; chmod -R go-w "$dest"
fi
ln -sfn "$dest" /opt/z4-telegram/plugin

echo "== Transcripción de audios: whisper.cpp local (Ubuntu) + modelo small (fijo, con suma comprobada)"
DEBIAN_FRONTEND=noninteractive apt-get install -y -q --no-install-recommends whisper.cpp opus-tools >/dev/null
m=/usr/local/share/z4-whisper/ggml-small.bin
if ! echo "$WHISPER_SHA  $m" | sha256sum -c --quiet - 2>/dev/null; then
  t=$(mktemp -d)
  curl -fsSL -o "$t/m.bin" "https://huggingface.co/ggerganov/whisper.cpp/resolve/$WHISPER_COMMIT/ggml-small.bin"
  echo "$WHISPER_SHA  $t/m.bin" | sha256sum -c --quiet -
  install -d -m 755 /usr/local/share/z4-whisper
  install -m 644 -o root -g root "$t/m.bin" "$m"
  rm -rf "$t"
fi

echo "== Adjuntos recibidos (audios, fotos, documentos): se borran a los 3 días (systemd-tmpfiles-clean.timer, a diario)"
# El plugin no borra nunca la carpeta inbox. El original sigue en Telegram; el texto de los audios queda en la
# conversación de la centralita y, si es tarea, en la bandeja.
# Peticiones de permiso: z4-permiso borra las suyas al salir; si muere de golpe, quedan restos (19-dic-2026).
printf '%s\n' 'e /var/lib/z4-telegram/inbox - - - 3d' 'e /var/lib/z4-telegram/permisos - - - 1d' > /etc/tmpfiles.d/z4-telegram.conf
chmod 644 /etc/tmpfiles.d/z4-telegram.conf

echo "== Scripts"
install -m 755 -o root -g root z4-telegram-puerta z4-tarea z4-telegram-enviar z4-telegram-respuesta z4-telegram-tema z4-centralita z4-transcribir z4-pendientes z4-tg-accion z4-tg-registro z4-permiso z4-permiso-hook z4-caida-comprobar /usr/local/bin/
# z4-tg-instalar (17-dic-2026): instala desde un commit; en sbin, solo para root.
install -m 755 -o root -g root z4-tg-instalar /usr/local/sbin/z4-tg-instalar
install -d -m 755 /usr/local/lib/z4-telegram/bin
install -m 755 -o root -g root bun-lanzador /usr/local/lib/z4-telegram/bin/bun
install -m 755 -o root -g root z4-tg-registro-mcp /usr/local/lib/z4-telegram/z4-tg-registro-mcp
install -m 644 -o root -g root tarea-settings.json /usr/local/lib/z4-telegram/tarea-settings.json

echo "== Registro: hook de acciones en la política gestionada de Claude Code (en hz498 solo valen esos hooks)"
install -d -m 755 -o root -g root /etc/claude-code/managed-settings.d
jq -e . managed-registro.json >/dev/null
install -m 644 -o root -g root managed-registro.json /etc/claude-code/managed-settings.d/z4-telegram-registro.json

echo "== Aprobar permisos por Telegram: hook PermissionRequest (prototipo, solo /home/agent/prueba-permiso)"
# Apagarlo al momento sin reinstalar: rm /etc/claude-code/managed-settings.d/z4-permiso.json
jq -e . z4-permiso.json >/dev/null
bash -n z4-permiso; bash -n z4-permiso-hook
install -m 644 -o root -g root z4-permiso.json /etc/claude-code/managed-settings.d/z4-permiso.json

echo "== Centralita (telegram_agent)"
install -d -m 750 -o telegram_agent -g telegram_agent /home/telegram_agent/trabajo
install -d -m 700 -o telegram_agent -g telegram_agent /home/telegram_agent/.claude
install -m 644 -o telegram_agent -g telegram_agent centralita/CLAUDE.md "$CENTRALITA_MD"
install -D -m 644 -o root -g root centralita/CLAUDE.md "$CENTRALITA_REF"
# Las webs de Z4 y de los clientes (centralita/webs-z4.txt) se abren sin pedir permiso: cada dominio y sus subdominios.
t=$(mktemp)
grep -v '^[[:space:]]*#' centralita/webs-z4.txt | awk 'NF{print $1}' \
  | jq -R . | jq -s --slurpfile s centralita/settings.json \
      '. as $d | $s[0] | .permissions.allow += [$d[] | "WebFetch(domain:\(.))", "WebFetch(domain:*.\(.))"]' > "$t"
install -m 600 -o telegram_agent -g telegram_agent "$t" /home/telegram_agent/.claude/settings.json
rm -f "$t"
rm -rf /home/telegram_agent/.bun
sed -i '/\.bun\/bin/d' /home/telegram_agent/.profile

echo "== Arranque de la centralita al encender el servidor (z4-centralita.service, 20-dic-2026)"
# Solo se habilita, no se arranca: si ya está en marcha, z4-centralita no hace nada; tras un reinicio, arranca sola.
systemd-analyze verify z4-centralita.service >/dev/null
install -m 644 -o root -g root z4-centralita.service /etc/systemd/system/z4-centralita.service
systemctl daemon-reload
systemctl enable z4-centralita.service

echo "== sudo"
visudo -cf sudoers >/dev/null
install -m 440 -o root -g root sudoers /etc/sudoers.d/z4-telegram

echo "Hecho. Arrancar: sudo -u telegram_agent -i /usr/local/bin/z4-centralita"
