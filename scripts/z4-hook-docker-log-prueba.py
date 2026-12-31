#!/usr/bin/env python3
"""Prueba de z4-hook-docker-log.py: las dos órdenes que llenaron un disco, las variantes y lo que tiene que dejar pasar.
Uso: python3 -B z4-hook-docker-log-prueba.py [ruta del hook]   (termina en «N bien, 0 mal»)"""
import json
import os
import subprocess
import sys

HOOK = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "z4-hook-docker-log.py")
PARA = {
    "31-dic, en una variable": "ssh x-root 'sudo -n bash -s' 2>/dev/null <<'E'\nR=\"docker run --rm -v /a:/b:ro rclone/rclone:1.58.1\"; D=z4remote:w\n$R cat $D/$h | docker exec -i backups sh -c 'openssl enc -d'\nE",
    "22-dic, dentro de un script": "ssh x-root 'sudo -n bash -s' <<'E'\ncat > /root/lee.sh <<'S'\n#!/bin/bash\ndocker run --rm --volume /a:/b rclone/rclone:1.58.1 cat z4remote:w/h.gz </dev/null 2>>e \\\n | openssl enc -d | tar -tvzf -\nS\nsystemd-run /root/lee.sh\nE",
    "tubería directa": "docker run --rm img cat x | wc -l",
    "por ssh": "ssh x-root 'sudo -n docker run --rm img cat x'",
    "el segundo sin límite": "docker run --log-driver none a b; docker run --rm c d",
    "partida en dos líneas": "docker run --rm \\\n  img cat x",
    "container run": "docker container run --rm img x",
    "create": "docker create --name a img",
    "fondo": "docker run -d --name a img",
    "la opción va en otra orden": "docker run --rm img x | grep -- '--log-driver none'",
}
PASA = {
    "con none": "docker run --rm --log-driver none img cat x | wc -l",
    "con =none": "docker run --rm --log-driver=none img cat x",
    "none en la línea siguiente": "docker run --rm \\\n --log-driver none img cat x",
    "registro con tope": "docker run -d --log-opt max-size=10m img",
    "exec": "docker exec -i backups sh -c 'cat x' | wc -l",
    "compose run": "docker compose run --rm --no-deps -T web php -v",
    "ps y logs": "docker ps -a; docker logs --tail 5 web",
    "buscar el texto": "grep -rn 'docker run ' ~/claude-config",
    "texto a un .md": "cat > nota.md <<'E'\nusa docker run --rm img\nE",
    "texto en python": "python3 - <<'E'\nx='docker run --rm img'\nE",
    "mensaje de commit": "git commit -m 'docs: docker run sin registro' -- f",
    "comentario": "# docker run --rm img\nls",
    "marca": "sed -i 's/a/docker run --rm img/' f  # z4-log-ok: es texto",
    "sin docker": "ls -la",
}


def hook(e):
    r = subprocess.run([sys.executable, "-I", "-B", HOOK], input=e, capture_output=True, text=True, timeout=10)
    return r.returncode, r.stdout, r.stderr


bien = mal = 0
for casos, espera in ((PARA, True), (PASA, False)):
    for nombre, orden in casos.items():
        rc, sal, err = hook(json.dumps({"tool_name": "Bash", "hook_event_name": "PreToolUse", "tool_input": {"command": orden}}))
        ok = rc == 0 and not err and ('"deny"' in sal) == espera
        bien, mal = bien + ok, mal + (not ok)
        print("bien" if ok else "MAL ", "para" if espera else "pasa", "-", nombre, err[:200])
for nombre, e in {"entrada rota": "{", "sin orden": '{"tool_name":"Bash"}', "otra herramienta": '{"tool_name":"Read","tool_input":{"command":"docker run a b"}}'}.items():
    ok = hook(e) == (0, "", "")
    bien, mal = bien + ok, mal + (not ok)
    print("bien" if ok else "MAL ", "calla -", nombre)
print(f"{bien} bien, {mal} mal")
sys.exit(bool(mal))
