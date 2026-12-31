#!/usr/bin/env python3
"""z4-hook-docker-log.py — hook PreToolUse (Bash): ningún `docker run` que pueda llenar el disco de un servidor.

Por qué (OK de Carlos, 31-dic-2026, lista [16]): Docker guarda en /var/lib/docker todo lo que un contenedor saca por
pantalla, aunque vaya a una tubería. Leer copias de Drive con `docker run … rclone cat | …` llenó el disco de iap-hz512
(22-dic-2026, 54 GB) y el de pr-elcorreodelorinoco-hz442 (31-dic-2026, 9,7 GB: la web cayó 17 minutos). El aviso estaba
en la skill z4-copia-drive y no se cargó: un texto no garantiza nada.

Rechaza la orden si lleva un `docker run` (o `docker create`) sin `--log-driver none` ni `--log-opt max-size=…`.
No mira si hay tubería: el 31-dic el `docker run` iba en una variable (R="docker run …"; $R cat … | …), y la opción no
cuesta nada en las órdenes pequeñas. Mira también dentro de `ssh … '…'` y de los heredoc que van a ssh, a bash o a un .sh.
- No cuenta el texto: heredoc hacia python o hacia .md, .txt, .json; lo que busca grep; echo; git commit.
- Si aun así se equivoca (es texto y no se ejecuta): `# z4-log-ok: <motivo>` en la orden la deja pasar.
- Solo para el usuario `agent`. Si algo falla, sale sin decir nada y la orden sigue.
Límites: no ve un `docker run` dentro de un script ya guardado en un fichero, ni `docker compose run` (no admite
--log-driver), ni otras formas de llenar un disco (descargar a un fichero, `docker logs` a un fichero).
Para comprobar una copia de Drive: ~/claude-config/agent-hz498/scripts/z4-copia-comprueba.sh.
"""
import json
import os
import pwd
import re
import sys

RUN = re.compile(r"""(?<![\w./-])(?:/usr/bin/)?docker(?:\s+(?:-H|--host|--context|--config|-l|--log-level)[=\s]\S+|\s+-D|\s+--debug)*
                     \s+(?:container\s+)?(?:run|create)(?=\s+[-\w$"'{/])""", re.X)
SEGURO = re.compile(r"""--log-driver[=\s]+["']?none\b|--log-opt[=\s]+["']?max-size=\d""")
PERMISO = re.compile(r"#\s*z4-log-ok:\s*\S")
HEREDOC = re.compile(r"<<-?\s*\\?(['\"]?)(\w+)\1")
TEXTO = re.compile(r"\bpython3?\b|\.(?:md|txt|json|jsonl|html|csv|tsv)\b|\bgit\b[^|;&]*\bcommit\b")
NO_EJECUTA = re.compile(r"(?:^|[|;&(]|\$\()\s*(?:sudo\s+(?:-\w+\s+)*)?(?:e?grep|rg|echo|printf|git\s+(?:\S+\s+)*?(?:commit|log|grep))\b[^|;&]*$")


def sin_texto(orden):
    """Quita los heredoc que son texto y los comentarios; une las líneas partidas con «\\»."""
    salida, fin = [], None
    for x in orden.split("\n"):
        if fin:
            if x.strip() == fin:
                fin = None
            continue
        m = HEREDOC.search(x)
        if m and TEXTO.search(x):
            fin = m.group(2)
        if not x.lstrip().startswith("#"):
            salida.append(x)
    return re.sub(r"\\\n\s*", " ", "\n".join(salida))


def peligrosas(orden):
    """Los `docker run` sin límite de registro que hay en la orden."""
    if "docker" not in orden or PERMISO.search(orden):
        return []
    malas = []
    for linea in sin_texto(orden).split("\n"):
        cortes = [m.start() for m in RUN.finditer(linea)]
        for i, a in enumerate(cortes):
            b = cortes[i + 1] if i + 1 < len(cortes) else len(linea)
            if NO_EJECUTA.search(linea[:a]):
                continue
            if not SEGURO.search(re.split(r"\s\|\s|;|&&", linea[a:b])[0]):
                malas.append(linea[a:b].strip()[:90])
    return malas


def main():
    try:
        if pwd.getpwuid(os.getuid()).pw_name != "agent":
            return
        e = json.load(sys.stdin)
        if e.get("tool_name") != "Bash":
            return
        malas = peligrosas((e.get("tool_input") or {}).get("command") or "")
    except Exception:
        return
    if malas:
        texto = ("[z4-docker-log] Orden NO ejecutada: `" + "`; `".join(malas[:3]) + "`. Docker guarda en el disco del "
                 "servidor todo lo que el contenedor saca por pantalla, aunque vaya a una tubería (22 y 31-dic-2026: dos "
                 "discos llenos y una web caída). Añade `--log-driver none` a cada `docker run` y repítela. Si es para "
                 "comprobar una copia de Drive, usa z4-copia-comprueba.sh (skill z4-copia-drive), que además vigila el "
                 "disco. Si es solo texto y no se ejecuta, añade `# z4-log-ok: <motivo>`.")
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                                 "permissionDecisionReason": texto}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
