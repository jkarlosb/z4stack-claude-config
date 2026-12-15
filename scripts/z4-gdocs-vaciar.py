#!/usr/bin/env python3
"""Genera las peticiones para vaciar una sección de un Google Doc dejando solo sus títulos.

Se usa al mover contenido a otro documento (skill z4-google-docs, mover-contenido.md). No escribe
nada: saca el lote de deleteContentRange que después se manda con update_doc en modo SUGGEST.

Se conserva: el título 1 de la sección (--inicio), todo hasta la línea que contiene --nota
(incluida) y los títulos H1 a H6 con texto. Se quita lo demás hasta el título 1 siguiente (--fin).
Si los límites no aparecen exactamente una vez, se para sin generar nada.

Estructura del documento, de una de estas dos formas:
  --json FICHERO   salida guardada de read_doc
  --clave FICHERO  clave JSON de una cuenta de servicio COMENTADORA del documento (un lector no ve las
                   sugerencias y las posiciones no cuadrarían); permiso de API de solo lectura: pide a la
                   API solo las posiciones y el texto, para los documentos que read_doc no puede leer

Uso:
  z4-gdocs-vaciar.py --doc ID (--json F | --clave F) --inicio T --fin T --nota T [--imagenes N]
                     [--trozo N] [--salida F]
Sin --salida solo cuenta. Con --imagenes N, se para si la sección tiene más de N imágenes
(las que hay en el documento nuevo).
"""
import argparse
import base64
import json
import sys
import time
import urllib.parse
import urllib.request

PARTE = ("startIndex,endIndex,paragraph(paragraphStyle/namedStyleType,positionedObjectIds,"
         "elements(startIndex,endIndex,textRun/content,inlineObjectElement/inlineObjectId))")
CAMPOS = ("documentId,revisionId,tabs(tabProperties/tabId,documentTab/body/content("
          + PARTE + ",table/rows,tableOfContents/content/startIndex,sectionBreak/sectionStyle/sectionType))")


def b64(b):
    return base64.urlsafe_b64encode(b).rstrip(b"=").decode()


def leer_api(doc, clave):
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding
    with open(clave, encoding="utf-8") as f:
        c = json.load(f)
    url_token = "https://oauth2.googleapis.com/token"
    ahora = int(time.time())
    cuerpo = (b64(b'{"alg":"RS256","typ":"JWT"}') + "." + b64(json.dumps({
        "iss": c["client_email"], "aud": url_token, "iat": ahora, "exp": ahora + 600,
        "scope": "https://www.googleapis.com/auth/documents.readonly"}).encode()))
    llave = serialization.load_pem_private_key(c["private_key"].encode(), None)
    firma = llave.sign(cuerpo.encode(), padding.PKCS1v15(), hashes.SHA256())
    datos = urllib.parse.urlencode({
        "grant_type": "urn:ietf:params:oauth:grant-type:jwt-bearer",
        "assertion": cuerpo + "." + b64(firma)}).encode()
    with urllib.request.urlopen(url_token, datos, timeout=60) as r:
        token = json.load(r)["access_token"]
    q = urllib.parse.urlencode({"includeTabsContent": "true", "fields": CAMPOS,
                                "suggestionsViewMode": "SUGGESTIONS_INLINE"})
    pet = urllib.request.Request(
        "https://docs.googleapis.com/v1/documents/" + urllib.parse.quote(doc) + "?" + q,
        headers={"Authorization": "Bearer " + token})
    with urllib.request.urlopen(pet, timeout=300) as r:
        return json.load(r)


def texto(e):
    return "".join(x.get("textRun", {}).get("content", "")
                   for x in e.get("paragraph", {}).get("elements", [])).strip()


def estilo(e):
    return e.get("paragraph", {}).get("paragraphStyle", {}).get("namedStyleType", "NORMAL_TEXT")


def es_titulo(e):
    # Solo H1-H6. «Subtítulo» y «Título» no cuentan: en EC parte 1 casi todo el texto es SUBTITLE.
    return estilo(e).startswith("HEADING_") and bool(texto(e))


def imagenes(e):
    p = e.get("paragraph", {})
    return (sum("inlineObjectElement" in x for x in p.get("elements", []))
            + len(p.get("positionedObjectIds", [])))


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--doc", required=True)
    g = a.add_mutually_exclusive_group(required=True)
    g.add_argument("--json")
    g.add_argument("--clave")
    for n in ("inicio", "fin", "nota"):
        a.add_argument("--" + n, required=True)
    a.add_argument("--imagenes", type=int)
    a.add_argument("--trozo", type=int, default=150, help="peticiones por lote")
    a.add_argument("--salida")
    a = a.parse_args()

    if a.json:
        with open(a.json, encoding="utf-8") as f:
            d = json.load(f)
        d = d.get("content", d)
    else:
        d = leer_api(a.doc, a.clave)
    if d.get("documentId") != a.doc:
        sys.exit("El fichero no es de ese documento: no se genera nada")

    sitios = []
    for t in d["tabs"]:
        c = t["documentTab"]["body"]["content"]
        h1 = [(i, texto(e)) for i, e in enumerate(c) if estilo(e) == "HEADING_1"]
        sitios += [(t["tabProperties"]["tabId"], c, i, [j for j, x in h1 if x == a.fin and j > i])
                   for i, x in h1 if x == a.inicio]
    if len(sitios) != 1 or len(sitios[0][3]) != 1:
        sys.exit(f"Límites no claros (inicios: {len(sitios)}): no se genera nada")
    tab, c, ini, (fin,) = sitios[0]
    nota = [i for i in range(ini + 1, fin) if a.nota in texto(c[i])]
    if len(nota) != 1:
        sys.exit(f"La nota aparece {len(nota)} veces en la sección: no se genera nada")

    seccion = c[nota[0] + 1:fin]
    raros = [e["startIndex"] for e in seccion if "paragraph" not in e]
    titulos = [e for e in seccion if es_titulo(e)]
    h1_dentro = [texto(e)[:60] for e in titulos if estilo(e) == "HEADING_1"]
    n_img = sum(imagenes(e) for e in seccion)
    rangos = []
    for e in seccion:
        if es_titulo(e):
            continue
        if rangos and rangos[-1][1] == e["startIndex"]:
            rangos[-1][1] = e["endIndex"]
        else:
            rangos.append([e["startIndex"], e["endIndex"]])
    print(f"Sección {c[ini]['startIndex']}-{c[fin]['startIndex']} ({tab}). Se quedan {len(titulos)} "
          f"títulos; se quitan {len(seccion) - len(titulos)} elementos en {len(rangos)} tramos. "
          f"Imágenes: {n_img}. Otros títulos 1 dentro: {h1_dentro or 'ninguno'}", file=sys.stderr)
    if raros:
        sys.exit(f"Hay tablas, índices o saltos en {raros}: revisar a mano, no se genera nada")
    if a.imagenes is not None and n_img > a.imagenes:
        sys.exit(f"Más imágenes que en el documento nuevo ({a.imagenes}): no se genera nada")
    if not a.salida:
        return
    rangos.reverse()   # de abajo arriba: lo borrado no mueve lo que queda por borrar
    with open(a.salida, "w", encoding="utf-8") as f:
        for i in range(0, len(rangos), a.trozo):
            f.write(json.dumps([{"deleteContentRange": {"range": {
                "startIndex": x, "endIndex": y, "tabId": tab}}} for x, y in rangos[i:i + a.trozo]],
                separators=(",", ":")) + "\n")
    if a.json:
        print("revisionId: " + d["revisionId"], file=sys.stderr)
    else:
        print("Con --clave, el revisionId no vale en el conector: ver mover-contenido.md", file=sys.stderr)


if __name__ == "__main__":
    main()
