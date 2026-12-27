#!/usr/bin/env python3
"""Hook PreToolUse (update_doc de Google Docs): pone en la llamada el lote que genera z4-gdocs-entrada.py,
para que Claude no tenga que copiarlo (Carlos, 27-dic-2026, opción A: sin llave nueva, por el conector de siempre).

Claude llama a update_doc con el documento, la revisión y una sola petición que apunta a la entrada:
  {"documentId": "ID",
   "requests": [{"z4_entrada": {"md": "/ruta/entrada.md", "at": 123, "sesion": "TÍTULO|URL|ID_LOCAL",
                                "tab": "t.0", "fecha": "AAAA-MM-DD", "img": ["1=ID:ALTO_PT"],
                                "fecha_futura": true, "hora_futura": true}}],
   "writeControl": {"writeMode": "SUGGEST", "requiredRevisionId": "REV"}}
md, at y sesion son obligatorios; lo demás, como en z4-gdocs-entrada.py.

- Cualquier otra llamada a update_doc (sin z4_entrada) pasa sin tocarla.
- Solo sugerencias: con otro writeMode, la rechaza (la edición directa sigue por la vía de siempre).
- Solo un .md de ~/work o de la carpeta temporal de Claude, sin carpetas ocultas en la ruta real: así una ruta
  equivocada o inyectada no lleva a un documento una llave de ~/.config ni una conversación.
- NO aprueba la llamada: la siguen revisando el modo auto y los permisos, con el lote ya puesto.
- Si algo falla con z4_entrada, rechaza la llamada y dice por qué.

Se instala con agent-hz498/scripts/z4-instala-hook-gdocs.sh, que copia también z4-gdocs-entrada.py y
z4_fechas.py: usa esas copias de root, así que un cambio en el script no cuenta aquí hasta reinstalar.
"""
import json
import os
import subprocess
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
CLAVE = "z4_entrada"
CAMPOS = {"md": str, "at": int, "sesion": str, "tab": str, "fecha": str, "img": list,
          "fecha_futura": bool, "hora_futura": bool}
TOPE_MD = 200_000  # bytes; la entrada más larga del 6 al 27-dic-2026 no llegaba a 40.000


class Rechazo(Exception):
    pass


def raices():
    return [os.path.realpath(os.path.expanduser("~/work")), os.path.realpath(f"/tmp/claude-{os.getuid()}")]


def ruta_valida(md):
    real = os.path.realpath(md)
    if not os.path.isabs(md) or not real.endswith(".md") or not os.path.isfile(real):
        raise Rechazo(f"«md» tiene que ser la ruta absoluta de un .md que exista: {md}")
    raiz = next((r for r in raices() if real.startswith(r + os.sep)), None)
    if raiz is None or any(p.startswith(".") for p in os.path.relpath(real, raiz).split(os.sep)):
        raise Rechazo(f"la entrada tiene que estar en ~/work o en la carpeta temporal, fuera de carpetas ocultas: {real}")
    if os.path.getsize(real) > TOPE_MD:
        raise Rechazo(f"la entrada pasa de {TOPE_MD} bytes")
    return real


def pedido(ti):
    """El contenido de z4_entrada, o None si la llamada no lo usa."""
    req = ti.get("requests")
    if isinstance(req, str):
        if CLAVE not in req:
            return None
        try:
            req = json.loads(req)
        except ValueError:
            raise Rechazo("«requests» no es un JSON válido")
    if not isinstance(req, list) or not any(isinstance(r, dict) and CLAVE in r for r in req):
        return None
    if len(req) != 1 or len(req[0]) != 1 or not isinstance(req[0][CLAVE], dict):
        raise Rechazo(f"«{CLAVE}» tiene que ser la única petición de la llamada")
    return req[0][CLAVE]


def lote(ti, p):
    for k, v in p.items():
        if k not in CAMPOS:
            raise Rechazo(f"campo desconocido: {k} (valen {', '.join(CAMPOS)})")
        if not isinstance(v, CAMPOS[k]) or (CAMPOS[k] is int and isinstance(v, bool)):
            raise Rechazo(f"«{k}» tiene que ser {CAMPOS[k].__name__}")
    for k in ("md", "at", "sesion"):
        if k not in p:
            raise Rechazo(f"falta «{k}»")
    wc = ti.get("writeControl")
    wc = wc if isinstance(wc, dict) else {}
    if wc.get("writeMode") != "SUGGEST":
        raise Rechazo("solo para sugerencias: writeControl.writeMode tiene que ser SUGGEST. La edición directa, con "
                      "z4-gdocs-entrada.py --editar y el lote en la llamada")
    doc, rev = ti.get("documentId"), wc.get("requiredRevisionId")
    if not isinstance(doc, str) or not doc or not isinstance(rev, str) or not rev:
        raise Rechazo("faltan documentId o writeControl.requiredRevisionId (sale de read_doc)")
    orden = [sys.executable, "-I", "-B", os.path.join(AQUI, "z4-gdocs-entrada.py"), f"--doc={doc}", f"--at={p['at']}",
             f"--revision={rev}", f"--sesion={p['sesion']}"]
    orden += [f"--{k}={p[k]}" for k in ("tab", "fecha") if p.get(k)]
    orden += [f"--img={i}" for i in p.get("img", [])]
    orden += [f"--{k.replace('_', '-')}" for k in ("fecha_futura", "hora_futura") if p.get(k)]
    r = subprocess.run(orden + ["--", ruta_valida(p["md"])], capture_output=True, encoding="utf-8", timeout=15)
    if r.returncode != 0:
        raise Rechazo(r.stderr.strip()[-1500:] or f"z4-gdocs-entrada.py ha salido con {r.returncode}")
    d = json.loads(r.stdout)
    # Lo que sale tiene que ser lo pedido: ese documento, esa revisión y como sugerencia.
    if d["documentId"] != doc or d["writeControl"] != {"writeMode": "SUGGEST", "requiredRevisionId": rev}:
        raise Rechazo("el lote generado no es el pedido")
    return d, r.stderr.strip()


def salida(**campos):
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", **campos}}))


def main():
    crudo = sys.stdin.read()
    try:
        ti = json.loads(crudo).get("tool_input") or {}
        p = pedido(ti)
        if p is None:
            return
        d, avisos = lote(ti, p)
        texto = d["requests"][0]["insertText"]["text"]
        nota = (f"z4-hook-gdocs: lote puesto en la llamada ({len(d['requests'])} peticiones, {len(texto)} caracteres de "
                f"texto; empieza por «{texto.split(chr(10), 1)[0][:100]}»). Comprueba el resultado con outline.")
        salida(updatedInput=d, additionalContext=nota + ("\n" + avisos if avisos else ""))
    except Rechazo as e:
        salida(permissionDecision="deny", permissionDecisionReason=f"z4-hook-gdocs: {e}")
    except Exception as e:
        if CLAVE not in crudo:  # un fallo nuestro no para una llamada que no usa el hook
            return
        salida(permissionDecision="deny", permissionDecisionReason=f"z4-hook-gdocs: fallo propio ({type(e).__name__}: {e})")


if __name__ == "__main__":
    main()
