#!/usr/bin/env python3
"""Convierte una entrada en Markdown sencillo en los argumentos de un update_doc de Google Docs
con las convenciones de Z4 (sección N del CLAUDE.md global):

- Todo el texto en morado oscuro 3 (#20124d); los enlaces, en el azul de Docs y subrayados.
- Un párrafo vacío después de cada párrafo, título y punto de lista.
- Viñetas de una en una (sangría por defecto de Docs, 36/18 pt).
- Estilo de párrafo explícito en cada párrafo nuevo y el color DESPUÉS del estilo
  (en modo SUGGEST, cambiar namedStyleType borra el color sugerido).
- Modo SUGGEST y requiredRevisionId siempre; con --editar, modo EDIT (solo en documentos donde
  Claude es editor y Carlos ha dado el OK de edición directa: sección N del CLAUDE.md global).

Markdown admitido (una línea por bloque):
  ## Título        -> HEADING_2   (### -> HEADING_3, #### -> HEADING_4)
  - Punto          -> viñeta
  Texto            -> párrafo normal
  **negrita**, [texto](https://url) y URLs sueltas https://… (enlazadas). Las `comillas
  invertidas` se quitan (los documentos de Z4 no usan monoespaciado).

Uso:
  z4-gdocs-entrada.py ENTRADA.md --doc ID --at INDICE --revision REV [--tab t.0] [--editar] > args.json
--at es el índice donde empieza el párrafo delante del cual va la entrada (p. ej. el startIndex
del H2 más reciente del historial, sacado con docs_index.py outline). La salida es el JSON con
documentId, requests y writeControl para pasar tal cual a update_doc.
"""
import argparse
import json
import re
import sys

MORADO = {"red": 0.1254902, "green": 0.07058824, "blue": 0.3019608}  # #20124d
AZUL = {"red": 0.06666667, "green": 0.33333334, "blue": 0.8}  # #1155cc, enlaces de Docs
ESTILOS = {"##": "HEADING_2", "###": "HEADING_3", "####": "HEADING_4"}
TOKEN = re.compile(r"\*\*(.+?)\*\*|\[([^\]]+)\]\((https?://[^)\s]+)\)|(https?://[^\s)»]+)")


def u16(s):
    return len(s.encode("utf-16-le")) // 2


def inline(texto):
    """Devuelve (texto plano, [(ini, fin, 'bold'|url)]) con posiciones UTF-16 relativas."""
    texto = texto.replace("`", "")
    plano, marcas, pos = "", [], 0
    for m in TOKEN.finditer(texto):
        plano += texto[pos:m.start()]
        ini = u16(plano)
        if m.group(1) is not None:
            plano += m.group(1)
            marcas.append((ini, u16(plano), "bold"))
        elif m.group(2) is not None:
            plano += m.group(2)
            marcas.append((ini, u16(plano), m.group(3)))
        else:
            url = m.group(4).rstrip(".,;:")
            resto = m.group(4)[len(url):]
            plano += url
            marcas.append((ini, u16(plano), url))
            plano += resto
        pos = m.end()
    plano += texto[pos:]
    return plano, marcas


def bloques(md):
    for linea in md.splitlines():
        linea = linea.rstrip()
        if not linea.strip():
            continue
        m = re.match(r"^(#{2,4}) (.+)$", linea)
        if m:
            yield ESTILOS[m.group(1)], False, m.group(2)
        elif re.match(r"^\s*[-*] ", linea):
            yield "NORMAL_TEXT", True, re.sub(r"^\s*[-*] ", "", linea)
        else:
            yield "NORMAL_TEXT", False, linea.strip()


def construye(md, doc, at, revision, tab, editar=False):
    def rng(a, b):
        r = {"startIndex": a, "endIndex": b}
        if tab:
            r["tabId"] = tab
        return r

    texto, parrafos, marcas = "", [], []
    for estilo, vineta, contenido in bloques(md):
        plano, ms = inline(contenido)
        ini = at + u16(texto)
        texto += plano + "\n"
        fin = at + u16(texto)
        parrafos.append((ini, fin, estilo, vineta))
        marcas += [(ini + a, ini + b, v) for a, b, v in ms]
        vacio = at + u16(texto)
        texto += "\n"  # párrafo vacío de separación
        parrafos.append((vacio, vacio + 1, "NORMAL_TEXT", False))
    if not parrafos:
        sys.exit("La entrada está vacía")
    fin_total = at + u16(texto)
    loc = {"index": at}
    if tab:
        loc["tabId"] = tab
    req = [{"insertText": {"location": loc, "text": texto}}]
    # 1) estilo de párrafo (antes que el color): todo NORMAL_TEXT y después los títulos
    req.append({"updateParagraphStyle": {"range": rng(at, fin_total),
                "paragraphStyle": {"namedStyleType": "NORMAL_TEXT"}, "fields": "namedStyleType"}})
    for a, b, estilo, _ in parrafos:
        if estilo != "NORMAL_TEXT":
            req.append({"updateParagraphStyle": {"range": rng(a, b),
                        "paragraphStyle": {"namedStyleType": estilo}, "fields": "namedStyleType"}})
    # 2) viñetas, una a una
    for a, b, _, vineta in parrafos:
        if vineta:
            req.append({"createParagraphBullets": {"range": rng(a, b),
                        "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE"}})
    # 3) color morado y sin negrita en todo lo insertado
    req.append({"updateTextStyle": {"range": rng(at, fin_total),
                "textStyle": {"foregroundColor": {"color": {"rgbColor": MORADO}}, "bold": False},
                "fields": "foregroundColor,bold"}})
    # 4) negritas y enlaces
    for a, b, v in marcas:
        if v == "bold":
            req.append({"updateTextStyle": {"range": rng(a, b), "textStyle": {"bold": True},
                        "fields": "bold"}})
        else:
            req.append({"updateTextStyle": {"range": rng(a, b), "textStyle": {
                "link": {"url": v}, "underline": True,
                "foregroundColor": {"color": {"rgbColor": AZUL}}},
                "fields": "link,underline,foregroundColor"}})
    return {"documentId": doc, "requests": req,
            "writeControl": {"writeMode": "EDIT" if editar else "SUGGEST", "requiredRevisionId": revision}}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("--doc", required=True)
    ap.add_argument("--at", type=int, required=True)
    ap.add_argument("--revision", required=True)
    ap.add_argument("--tab", default="")
    ap.add_argument("--editar", action="store_true", help="edición directa (modo EDIT) en lugar de sugerencia")
    a = ap.parse_args()
    md = open(a.entrada, encoding="utf-8").read()
    sys.stdout.reconfigure(encoding="utf-8")  # algunos servidores tienen locale ISO-8859-1
    json.dump(construye(md, a.doc, a.at, a.revision, a.tab, a.editar), sys.stdout, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
