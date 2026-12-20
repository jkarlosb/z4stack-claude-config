#!/usr/bin/env python3
"""z4-agente-modelo: hook PreToolUse de Claude Code sobre la herramienta Agent (Carlos, 20-dic-2026).

Red de seguridad de la regla «Subagentes y modelo: con cabeza y avisando si es
caro» (CLAUDE.md global, sección D). No limita nada: solo rechaza lanzar un
subagente sin decir qué modelo usa, para que Claude lo piense en ese momento en
vez de heredar el del hilo (19-dic-2026: 8 agentes heredaron Fable alto para
leer pendientes, unos 23 $ a precio de API, sin avisar). Con el modelo puesto,
sea cual sea (Fable incluido), pasa.

No entran:
  - web-fetch, Explore y statusline-setup: eligen su propio modelo barato.
  - fork: corre siempre en el modelo del hilo y no admite otro; lo cubre la regla.
  - Zentralita (usuario telegram_agent): Carlos, 20-dic-2026, «No».
Nunca falla la petición: ante cualquier error, sale con 0 sin decir nada.
"""
import json, os, pwd, sys

EXENTOS = {"web-fetch", "Explore", "statusline-setup", "fork"}
USUARIOS_FUERA = {"telegram_agent"}

MOTIVO = ("[z4-agente-modelo] Lanza el agente con el modelo explícito (parámetro model; y effort si conviene), "
          "elegido para esta tarea: sin él hereda el del hilo{hilo}. Antes piensa si hace falta un agente o lo "
          "haces tú con Read. Si es caro (varios agentes, Opus o Fable; como orientación, más de unos 5 $), "
          "díselo antes a Carlos —cuántos, qué modelo, qué esfuerzo y coste estimado— y espera su OK "
          "(CLAUDE.md global, D: «Subagentes y modelo»).")


def modelo_del_hilo(ruta):
    """El modelo de la última respuesta del hilo principal, o '' si no se sabe."""
    try:
        with open(ruta, "rb") as f:
            f.seek(0, 2)
            f.seek(max(0, f.tell() - (1 << 20)))
            lineas = f.read().splitlines()
        for l in reversed(lineas):
            try:
                d = json.loads(l)
            except ValueError:
                continue
            if isinstance(d, dict) and d.get("type") == "assistant" and not d.get("isSidechain"):
                return (d.get("message") or {}).get("model") or ""
    except OSError:
        pass
    return ""


def main():
    if pwd.getpwuid(os.getuid()).pw_name in USUARIOS_FUERA:
        return
    e = json.load(sys.stdin)
    if e.get("tool_name") not in ("Agent", "Task"):
        return
    ti = e.get("tool_input") or {}
    if ti.get("subagent_type") in EXENTOS:
        return
    if str(ti.get("model") or "").strip():
        return
    m = modelo_del_hilo(e.get("transcript_path") or "")
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": "deny",
        "permissionDecisionReason": MOTIVO.format(hilo=f" ({m})" if m else ""),
    }}, ensure_ascii=False))


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
