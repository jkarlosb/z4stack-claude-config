#!/usr/bin/env python3
"""Convierte una entrada en Markdown sencillo en los argumentos de un update_doc de Google Docs
con las convenciones de Z4 (sección N del CLAUDE.md global):

- Todo el texto en morado oscuro 3 (#20124d); los enlaces, en el azul de Docs y subrayados;
  los títulos (# a ####), sin formato propio: color, fuente, tamaño y negrita del estilo del
  documento, como uno escrito a mano (Carlos, 14-dic-2026 el color; 20-dic-2026 todo).
- Un párrafo vacío después de cada párrafo, título y punto de lista.
- Viñetas de una en una (sangría por defecto de Docs, 36/18 pt).
- Estilo de párrafo explícito en cada párrafo nuevo y el color DESPUÉS del estilo
  (en modo SUGGEST, cambiar namedStyleType borra el color sugerido).
- Modo SUGGEST y requiredRevisionId siempre; con --editar, modo EDIT (solo en documentos donde
  Claude es editor y Carlos ha dado el OK de edición directa: sección N del CLAUDE.md global).

Markdown admitido (una línea por bloque):
  # Título         -> HEADING_1   (## -> HEADING_2, ### -> HEADING_3, #### -> HEADING_4)
  - Punto          -> viñeta
  Texto            -> párrafo normal
  §1               -> (línea sola) la imagen 1 de --img, en su propio párrafo (§2, §3…)
  ¤ · Carlos (Claude) -> chip de fecha de --fecha (por defecto hoy; nunca futura) en el lugar de ¤ (p. ej. la línea de fecha y autor)
  **negrita**, [texto](https://url) y URLs sueltas https://… (enlazadas). Las `comillas
  invertidas` se quitan (los documentos de Z4 no usan monoespaciado).
  ```                -> abre y cierra un bloque de código: sus líneas van tal cual (espacios, líneas
                        vacías, sin negritas ni enlaces), en Roboto Mono, sin párrafos vacíos entre
                        ellas; uno solo al final del bloque. Para código que alguien copiará (sha256).
  @sesion          -> (línea sola) dónde va la línea de la sesión de origen; si no está, va
                        después del título, o de la línea de fecha y autor (¤) si la sigue.

Sesión de origen (CLAUDE.md global, sección O; Carlos, 14-dic-2026): --sesion es obligatorio,
"TÍTULO|https://claude.ai/code/session_…|ID_LOCAL" (get_session sin argumentos y el nombre del
.jsonl de ~/.claude/projects/<proyecto>/). Sale como «Chats IA usados: <título enlazado> · id
local <id>» (Carlos, 30-dic-2026; antes, «Sesión:»).

Imágenes: --img N=ID_DE_DRIVE:ALTO_PT (ancho fijo de 449,8 pt, el de la página; alto = 449,8 × alto
del PNG / ancho del PNG). El PNG tiene que estar compartido como «cualquiera con el enlace»
(sección N). El chip de fecha va al final del lote, con su color, como pide la sección N.

Uso:
  z4-gdocs-entrada.py ENTRADA.md --doc ID --at INDICE --revision REV --sesion "TÍTULO|URL|ID"
                      [--tab t.0] [--editar] [--img 1=ID:ALTO_PT ...] [--fecha AAAA-MM-DD [--fecha-futura]]
                      [--hora-futura] > args.json
Se para si el texto trae una hora de hoy que aún no ha llegado (OK de Carlos, 20-dic-2026), con la fecha
delante en la misma línea (¤ cuenta como --fecha); --hora-futura lo permite, solo para un plazo.
--at es el índice donde empieza el párrafo delante del cual va la entrada (p. ej. el startIndex
del H2 más reciente del historial, sacado con docs_index.py outline). La salida es el JSON con
documentId, requests y writeControl para pasar tal cual a update_doc.
"""
import argparse
import datetime
import json
import os
import re
import sys

sys.dont_write_bytecode = True  # sin __pycache__ en claude-config
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import z4_fechas  # noqa: E402  (fechas futuras, CLAUDE.md global, sección I)

MORADO = {"red": 0.1254902, "green": 0.07058824, "blue": 0.3019608}  # #20124d
AZUL = {"red": 0.06666667, "green": 0.33333334, "blue": 0.8}  # #1155cc, enlaces de Docs
ESTILOS = {"#": "HEADING_1", "##": "HEADING_2", "###": "HEADING_3", "####": "HEADING_4"}
MONO = "Roboto Mono"  # bloques de código
ANCHO_IMG = 449.8  # pt: el ancho útil de página que usan las imágenes de los documentos de Z4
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


def bloques(md, sesion):
    """(estilo, viñeta, contenido, tipo): tipo = 'texto', 'codigo' o 'fin_codigo'."""
    lineas, codigo, puesta = md.splitlines(), False, False
    linea_sesion = "Chats IA usados: [{0}]({1}) · id local {2}".format(*sesion)
    for n, linea in enumerate(lineas):
        if linea.strip() == "```":
            codigo = not codigo
            if not codigo:
                yield "NORMAL_TEXT", False, "", "fin_codigo"
            continue
        if codigo:
            yield "NORMAL_TEXT", False, linea.rstrip("\r"), "codigo"
            continue
        linea = linea.rstrip()
        if not linea.strip():
            continue
        if linea.strip() == "@sesion":
            if puesta:
                sys.exit("@sesion repetido")
            puesta = True
            yield "NORMAL_TEXT", False, linea_sesion, "texto"
            continue
        m = re.match(r"^(#{1,4}) (.+)$", linea)
        if m:
            yield ESTILOS[m.group(1)], False, m.group(2), "texto"
        elif re.match(r"^\s*[-*] ", linea):
            yield "NORMAL_TEXT", True, re.sub(r"^\s*[-*] ", "", linea), "texto"
        else:
            yield "NORMAL_TEXT", False, linea.strip(), "texto"
        sig = next((x for x in lineas[n + 1:] if x.strip()), "")
        if not puesta and "¤" not in sig and "@sesion" not in (x.strip() for x in lineas[n + 1:]):
            puesta = True
            yield "NORMAL_TEXT", False, linea_sesion, "texto"
    if codigo:
        sys.exit("Bloque de código sin cerrar (falta ```)")


def construye(md, doc, at, revision, tab, sesion, editar=False, imgs=None, fecha=None):
    def rng(a, b):
        r = {"startIndex": a, "endIndex": b}
        if tab:
            r["tabId"] = tab
        return r

    texto, parrafos, marcas, mono = "", [], [], []
    for estilo, vineta, contenido, tipo in bloques(md, sesion):
        if tipo == "codigo":  # tal cual, sin marcas ni párrafo vacío detrás
            ini = at + u16(texto)
            texto += contenido + "\n"
            mono.append((ini, at + u16(texto)))
            parrafos.append((ini, at + u16(texto), "NORMAL_TEXT", False))
            continue
        if tipo == "texto":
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
    # 3b) los títulos, sin ningún formato propio: color, negrita, fuente y tamaño los pone el
    #     estilo del documento, como un título escrito a mano (Carlos, 14-dic-2026 el color;
    #     20-dic-2026 todo: el paso 3 les dejaba «bold: false» y salían sin la negrita del estilo).
    #     «fields: *» con textStyle vacío = se quita todo, también lo heredado del texto de al lado.
    #     Los enlaces y negritas del propio título se ponen después (paso 5).
    for a, b, estilo, _ in parrafos:
        if estilo != "NORMAL_TEXT":
            req.append({"updateTextStyle": {"range": rng(a, b), "textStyle": {},
                        "fields": "*"}})
    # 4) código en monoespaciado
    for a, b in mono:
        req.append({"updateTextStyle": {"range": rng(a, b), "textStyle": {
            "weightedFontFamily": {"fontFamily": MONO}}, "fields": "weightedFontFamily"}})
    # 5) negritas y enlaces
    for a, b, v in marcas:
        if v == "bold":
            req.append({"updateTextStyle": {"range": rng(a, b), "textStyle": {"bold": True},
                        "fields": "bold"}})
        else:
            req.append({"updateTextStyle": {"range": rng(a, b), "textStyle": {
                "link": {"url": v}, "underline": True,
                "foregroundColor": {"color": {"rgbColor": AZUL}}},
                "fields": "link,underline,foregroundColor"}})
    req = marcadores(req, at, tab, imgs or {}, fecha)
    return {"documentId": doc, "requests": req,
            "writeControl": {"writeMode": "EDIT" if editar else "SUGGEST", "requiredRevisionId": revision}}


def desplaza(obj, pos, d):
    """Resta d a todo índice (startIndex, endIndex, index) mayor que pos."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("startIndex", "endIndex", "index") and isinstance(v, int) and v > pos:
                obj[k] = v - d
            else:
                desplaza(v, pos, d)
    elif isinstance(obj, list):
        for v in obj:
            desplaza(v, pos, d)


def marcadores(req, at, tab, imgs, fecha):
    """Quita §N y ¤ del texto, corrige los índices y añade imágenes y chip de fecha al final."""
    texto = req[0]["insertText"]["text"]
    marcas = [(i, "img", texto[i + 1]) if c == "§" else (i, "fecha", None)
              for i, c in enumerate(texto) if c in "§¤"]
    if not marcas:
        return req
    loc = (lambda i: {"index": i, "tabId": tab}) if tab else (lambda i: {"index": i})
    imagenes, fechas = [], []
    for i, tipo, n in sorted(marcas, reverse=True):  # del último al primero
        pos = at + u16(texto[:i])
        quita = 2 if tipo == "img" else 1
        texto = texto[:i] + texto[i + quita:]
        desplaza(req[1:], pos, quita)
        desplaza(imagenes, pos, quita)
        fechas = [f - quita if f > pos else f for f in fechas]
        if tipo == "img":
            if n not in imgs:
                sys.exit(f"Falta --img {n}=ID:ALTO_PT para §{n}")
            fid, alto = imgs[n].rsplit(":", 1)
            imagenes.append({"insertInlineImage": {
                "uri": f"https://drive.google.com/uc?export=view&id={fid}", "location": loc(pos),
                "objectSize": {"width": {"magnitude": ANCHO_IMG, "unit": "PT"},
                               "height": {"magnitude": float(alto), "unit": "PT"}}}})
        else:
            if not fecha:
                sys.exit("Hay un ¤ y falta --fecha AAAA-MM-DD")
            fechas.append(pos)
    req[0]["insertText"]["text"] = texto
    # imágenes de la más alta a la más baja (no se mueven entre sí); la fecha, la última
    req += sorted(imagenes, key=lambda q: -q["insertInlineImage"]["location"]["index"])
    # rangos de los títulos (ya desplazados): un chip dentro de un título va sin color, como el título
    titulos = [q["updateTextStyle"]["range"] for q in req if "updateTextStyle" in q
               and q["updateTextStyle"]["textStyle"] == {} and q["updateTextStyle"]["fields"] == "foregroundColor"]
    for pos in sorted(fechas, reverse=True):
        rango = {"startIndex": pos, "endIndex": pos + 1}
        if tab:
            rango["tabId"] = tab
        en_titulo = any(r["startIndex"] <= pos < r["endIndex"] for r in titulos)
        req.append({"insertDate": {"location": loc(pos), "dateElementProperties": {
            "timestamp": f"{fecha}T12:00:00Z", "dateFormat": "DATE_FORMAT_MONTH_DAY_YEAR_ABBREVIATED",
            "locale": "es", "timeFormat": "TIME_FORMAT_DISABLED"}}})
        req.append({"updateTextStyle": {"range": rango,
                    "textStyle": {} if en_titulo else {"foregroundColor": {"color": {"rgbColor": MORADO}}},
                    "fields": "foregroundColor"}})
    return req


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada")
    ap.add_argument("--doc", required=True)
    ap.add_argument("--at", type=int, required=True)
    ap.add_argument("--revision", required=True)
    ap.add_argument("--tab", default="")
    ap.add_argument("--editar", action="store_true", help="edición directa (modo EDIT) en lugar de sugerencia")
    ap.add_argument("--img", action="append", default=[], metavar="N=ID:ALTO_PT",
                    help="imagen para el marcador §N (ID de Drive y alto en pt)")
    ap.add_argument("--fecha", metavar="AAAA-MM-DD",
                    help="fecha del chip que sustituye a ¤ (por defecto, hoy en Madrid; nunca futura)")
    ap.add_argument("--fecha-futura", action="store_true",
                    help="permite un --fecha posterior a hoy (solo para un plazo, nunca para un hecho)")
    ap.add_argument("--hora-futura", action="store_true",
                    help="permite una hora de hoy que aún no ha llegado (solo para un plazo, nunca para un hecho)")
    ap.add_argument("--sesion", required=True, metavar="TÍTULO|URL|ID_LOCAL",
                    help="sesión de origen (obligatoria; CLAUDE.md global, sección O)")
    a = ap.parse_args()
    sesion = a.sesion.split("|")
    if (len(sesion) != 3 or not sesion[0].strip()
            or not re.fullmatch(r"https://claude\.ai/code/session_\w+", sesion[1])
            or not re.fullmatch(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}", sesion[2])):
        sys.exit("--sesion mal formada: se espera \"TÍTULO|https://claude.ai/code/session_…|ID_LOCAL\"")
    imgs = {}
    for i in a.img:
        if not re.fullmatch(r"\d=[\w-]+:\d+(\.\d+)?", i):
            sys.exit(f"--img mal formada: {i} (se espera N=ID:ALTO_PT)")
        n, v = i.split("=", 1)
        imgs[n] = v
    hoy = z4_fechas.hoy()
    if a.fecha is None:
        a.fecha = hoy.isoformat()
    try:
        f = datetime.date.fromisoformat(a.fecha)
    except ValueError:
        sys.exit(f"--fecha mal formada: {a.fecha} (se espera AAAA-MM-DD)")
    if f > hoy and not a.fecha_futura:
        sys.exit(f"--fecha {a.fecha} es posterior a hoy ({hoy}): un hecho nunca lleva fecha futura. "
                 "Si es un plazo, añade --fecha-futura.")
    md = open(a.entrada, encoding="utf-8").read()
    for n, literal, _ in z4_fechas.futuras(md, hoy):
        print(f"Aviso: fecha futura en la línea {n} de la entrada: {literal} (¿plazo o error?)", file=sys.stderr)
    horas = z4_fechas.horas_futuras(md.replace("¤", a.fecha))
    if horas and not a.hora_futura:
        sys.exit(f"Hora futura en la entrada (ahora son las {z4_fechas.ahora():%H:%M}, hora de Madrid). Las horas salen "
                 "de `date`; si es un plazo, añade --hora-futura:\n"
                 + "\n".join(f"  línea {n}, {literal}: {linea.strip()[:160]}" for n, literal, linea in horas))
    sys.stdout.reconfigure(encoding="utf-8")  # algunos servidores tienen locale ISO-8859-1
    json.dump(construye(md, a.doc, a.at, a.revision, a.tab, sesion, a.editar, imgs, a.fecha), sys.stdout, ensure_ascii=False)
    print()


if __name__ == "__main__":
    main()
