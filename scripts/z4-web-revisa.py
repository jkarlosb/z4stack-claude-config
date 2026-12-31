#!/home/agent/.local/share/z4-navegador/bin/python
"""Revisa una web con un navegador de verdad: una página de cada tipo y, si es tienda, la compra sin enviar el pedido.

Uso:  z4-web-revisa.py URL [--lista FICHERO] [--max N] [--compra URL_PRODUCTO] [--capturas CARPETA]

Para qué (Carlos, 30-dic-2026, Corner Salud): tras actualizar un plugin, «no es necesaria compra, pero sí que revises tú
la web con Chromium», y que quede hecho para la próxima vez. Antes y después de un mantenimiento, con las mismas URL.

- Páginas: URL y una por cada tipo (primer tramo de la ruta), de los enlaces de la portada. Con --lista, de la salida
  de z4-web-paginas.py, que encuentra más. Y una dirección que no existe, que tiene que dar 404.
- En una sola carga por página: código, título, H1, error crítico de PHP, errores de JavaScript, recursos propios
  que fallan (4xx/5xx) y que la dirección canónica sea la de la propia página. Con --capturas, además una imagen de cada una: mirarla, el texto no dice si se ve bien.
- --compra: producto, añadir al carrito y pantalla de pago (métodos y botón). NUNCA pulsa el botón del pedido y además
  corta en el navegador las peticiones que lo crearían.
Salida: una línea por página. Sale con 0 si todo va bien, con 1 si hay algo que mirar y con 2 si la portada no carga.
No cubre: el pago, los correos, los formularios ni GA4/GTM (se prueban aparte: «Revisión tras mantenimientos»).
"""
import argparse
import os
import re
import sys
import urllib.parse as up

from playwright.sync_api import sync_playwright

PEDIDO = re.compile(r"wc-ajax=checkout\b|/wc/store(?:/v\d+)?/checkout\b|/wp-json/wc/v\d+/orders\b")
FICHEROS = re.compile(r"\.(?:jpe?g|png|gif|svg|webp|pdf|zip|mp4|css|js|xml)$", re.I)
COOKIES = re.compile(r"^\s*(?:rechazar|denegar|rechazar todas?|solo (?:las )?necesarias|reject all|deny)\s*$", re.I)
JS = """() => ({t: document.title.slice(0, 60), h1: ((document.querySelector('h1') || {}).innerText || '').slice(0, 50),
  fatal: /Fatal error|critical error|error crítico/i.test(document.body.innerText), largo: document.body.innerText.length,
  can: (document.querySelector('link[rel=canonical]') || {}).href || ''})"""


def canonica_rara(canonica, url):
    """La canónica tiene que ser la propia página: mismo dominio y ruta, y sin ?p= ni ?page_id= (31-dic-2026, Corner Salud:
    una página publicada por WP-CLI sin cargar los plugins dejó en Yoast la dirección de cuando era borrador)."""
    if not canonica:
        return False
    c, u = up.urlparse(canonica), up.urlparse(url)
    limpia = lambda x: (x.netloc.lower().removeprefix("www."), x.path.rstrip("/"))
    return limpia(c) != limpia(u) or bool(re.search(r"(?:^|&)(?:p|page_id)=\d", c.query))


def corta_pedido(url, metodo):
    return metodo != "GET" and PEDIDO.search(url) is not None


def una_por_tipo(urls, portada, tope):
    """Una URL por tipo: el primer tramo de la ruta si tiene varios; las sueltas (/contacto/) cuentan como un tipo."""
    base, vistos, salen = up.urlparse(portada), set(), []
    for u in urls:
        p = up.urlparse(u.split("#")[0])
        tramos = [x for x in p.path.split("/") if x]
        if p.netloc.lower() != base.netloc.lower() or p.query or not tramos or FICHEROS.search(p.path) \
                or tramos[0].startswith("wp-") or tramos[0] in ("cart", "carrito", "checkout", "finalizar-compra"):
            continue
        tipo = tramos[0] if len(tramos) > 1 else "(suelta)"
        if tipo not in vistos and len(salen) < tope:
            vistos.add(tipo)
            salen.append(up.urlunparse((p.scheme, p.netloc, p.path, "", "", "")))
    return salen


class Revision:
    def __init__(self, pagina, dominio, capturas):
        self.p, self.dominio, self.capturas = pagina, dominio, capturas
        self.fallos, self.n, self.mal = [], 0, 0
        pagina.on("pageerror", lambda e: self.fallos.append("JavaScript: " + str(e)[:120]))
        pagina.on("response", self.respuesta)

    def respuesta(self, r):
        if r.status >= 400 and r.request.resource_type != "document" and self.dominio in up.urlparse(r.url).netloc:
            self.fallos.append(f"recurso {r.status}: {r.url.split('?')[0][:110]}")

    def abre(self, url, nombre, espera=200):
        try:
            r = self.p.goto(url, wait_until="domcontentloaded", timeout=45000)
            codigo = r.status if r else 0
        except Exception as e:
            print(f"MAL  {nombre} | {url} | no carga: {str(e).splitlines()[0][:90]}")
            self.mal += 1
            return None
        return self.mira(nombre, codigo, espera)

    def mira(self, nombre, codigo, espera=200):
        try:
            self.p.wait_for_load_state("networkidle", timeout=15000)
        except Exception:
            pass
        x = self.p.evaluate(JS)
        self.n += 1
        if self.capturas:
            self.p.screenshot(path=os.path.join(self.capturas, f"{self.n:02d}-{re.sub(r'[^a-z0-9-]+', '_', nombre.lower())}.jpg"),
                              type="jpeg", quality=50)
        if codigo == 200 and canonica_rara(x["can"], self.p.url):
            self.fallos.append("canónica distinta de la página: " + x["can"][:110])
        malo = codigo != espera or x["fatal"] or x["largo"] < 100 or bool(self.fallos)
        self.mal += malo
        print(f"{'MAL ' if malo else 'bien'} {nombre} | {codigo} | {self.p.url.split('?')[0][:90]} | «{x['t']}» | h1 «"
              + " ".join(x["h1"].split()) + f"» | texto {x['largo']}" + (" | ERROR CRÍTICO" if x["fatal"] else ""))
        for f in list(dict.fromkeys(self.fallos))[:5]:
            print("       " + f)
        self.fallos.clear()
        return x


def compra(rev, producto, portada):
    p = rev.p
    if not rev.abre(producto, "producto"):
        return
    boton = p.locator("button.single_add_to_cart_button, .single_add_to_cart_button").first
    if boton.count() == 0:
        print("MAL  compra | no hay botón de añadir al carrito")
        rev.mal += 1
        return
    try:
        boton.click(timeout=10000)
        p.wait_for_timeout(2500)
    except Exception as e:
        print("MAL  compra | el clic falla: " + str(e).splitlines()[0][:100])
        rev.mal += 1
        return
    if not p.locator("#place_order, .wc-block-components-checkout-place-order-button").count():
        enlace = p.locator("a.checkout-button, a[href*='checkout'], a[href*='finalizar-compra']").first
        destino = enlace.get_attribute("href") if enlace.count() else up.urljoin(portada, "/checkout/")
        rev.fallos.clear()
        if not rev.abre(up.urljoin(portada, destino), "pago"):
            return
    else:
        rev.mira("pago", 200)
    metodos = p.evaluate("() => [...document.querySelectorAll('.wc_payment_method > label, .wc-block-components-radio-control__label')]"
                         ".map(e => e.innerText.trim().slice(0, 40)).filter(Boolean)")
    botones = p.locator("#place_order, .wc-block-components-checkout-place-order-button").count()
    malo = not metodos or not botones
    rev.mal += malo
    print(f"{'MAL ' if malo else 'bien'} compra | métodos de pago: {', '.join(metodos) or 'ninguno'} | botón de pedido: "
          f"{'sí' if botones else 'no'} | pedido no enviado")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--lista")
    ap.add_argument("--max", type=int, default=8)
    ap.add_argument("--compra")
    ap.add_argument("--capturas")
    a = ap.parse_args()
    dominio = up.urlparse(a.url).netloc.lower().removeprefix("www.")
    if not dominio:
        ap.error("URL completa, con https://")
    if a.capturas:
        os.makedirs(a.capturas, exist_ok=True)
    with sync_playwright() as pw:
        nav = pw.chromium.launch()
        p = nav.new_context(viewport={"width": 1280, "height": 900}, locale="es-ES").new_page()
        p.route("**/*", lambda r: r.abort() if corta_pedido(r.request.url, r.request.method) else r.continue_())
        rev = Revision(p, dominio, a.capturas)
        if not rev.abre(a.url, "portada"):
            sys.exit(2)
        portada = p.url
        aviso = p.get_by_role("button", name=COOKIES)
        if aviso.count():
            try:
                aviso.first.click(timeout=3000)
            except Exception:
                pass
        if a.lista:
            with open(a.lista, encoding="utf-8") as f:
                urls = [c for linea in f for c in linea.rstrip("\n").split("\t") if c.startswith("http")]
        else:
            urls = p.evaluate("() => [...document.querySelectorAll('a[href]')].map(x => x.href)")
        for u in una_por_tipo(urls, portada, a.max):
            rev.abre(u, [x for x in up.urlparse(u).path.split("/") if x][-1][:30])
            p.wait_for_timeout(1000)
        rev.abre(up.urljoin(portada, "/z4-esta-pagina-no-existe/"), "404", espera=404)
        if a.compra:
            compra(rev, a.compra, portada)
        nav.close()
    print(f"RESULTADO: {rev.n} páginas, {rev.mal} con algo que mirar")
    sys.exit(1 if rev.mal else 0)


if __name__ == "__main__":
    main()
