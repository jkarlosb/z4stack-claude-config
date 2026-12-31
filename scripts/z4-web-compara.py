#!/home/agent/.local/share/z4-navegador/bin/python
"""Compara una web con su copia, página a página: qué ficheros externos y propios carga cada una y qué trozo se ve distinto.

Uso:  z4-web-compara.py URL_ORIGINAL URL_COPIA [/ruta/ …]     (sin rutas, la portada)

Para qué (31-dic-2026, muriblat.com): di por igual una copia a la que le faltaba el icono de accesibilidad; salía en mi
propia captura del original y no lo vi. Códigos, títulos y textos iguales no dicen que se vea lo mismo.
- Una carga por página y web. Compara los .js y .css (sin «?ver=», con el dominio de la copia cambiado por el original).
- Compara la primera pantalla y dice en qué zona (3x3) hay diferencias. Un vídeo o un carrusel también dan diferencia.
Salida: 0 si todo es igual, 1 si algo es distinto (hay que mirarlo y contarlo) y 2 si una página no carga.
No cubre: lo que hay más abajo de la primera pantalla (solo sus ficheros), el panel ni los formularios.
"""
import base64
import sys
import urllib.parse as up

from playwright.sync_api import sync_playwright

ZONAS = ["arriba-izq", "arriba-centro", "arriba-dcha", "centro-izq", "centro", "centro-dcha", "abajo-izq", "abajo-centro", "abajo-dcha"]
# Compara dos capturas en el propio navegador (sin más librerías): píxeles distintos en cada zona
JS = """async ([a, b]) => { const d = await Promise.all([a, b].map(async s => { const i = new Image(); i.src = 'data:image/png;base64,' + s;
  await i.decode(); const c = document.createElement('canvas'); c.width = 1280; c.height = 900; const x = c.getContext('2d');
  x.drawImage(i, 0, 0); return x.getImageData(0, 0, 1280, 900).data; })); const z = Array(9).fill(0);
  for (let y = 0; y < 900; y++) for (let x = 0; x < 1280; x++) { const k = (y * 1280 + x) * 4;
    if (Math.abs(d[0][k] - d[1][k]) + Math.abs(d[0][k+1] - d[1][k+1]) + Math.abs(d[0][k+2] - d[1][k+2]) > 90)
      z[Math.floor(y / 300) * 3 + Math.min(2, Math.floor(x * 3 / 1280))]++; } return z; }"""


def carga(nav, url):
    vistos, pg = set(), nav.new_page(viewport={"width": 1280, "height": 900})
    pg.on("response", lambda r: vistos.add(r.url.split("?")[0]) if r.request.resource_type in ("script", "stylesheet") and r.ok and r.url.startswith("http") else None)
    r = pg.goto(url, wait_until="load", timeout=60000)
    pg.wait_for_timeout(5000)
    img = base64.b64encode(pg.screenshot()).decode()
    pg.close()
    return r.status if r else 0, vistos, img


def main(a):
    if len(a) < 2:
        sys.exit(__doc__)
    orig, copia, rutas, mal = a[0].rstrip("/"), a[1].rstrip("/"), a[2:] or ["/"], 0
    h1, h2 = up.urlparse(orig).netloc, up.urlparse(copia).netloc
    with sync_playwright() as p:
        nav = p.chromium.launch()
        for ruta in rutas:
            (c1, f1, i1), (c2, f2, i2) = carga(nav, orig + ruta), carga(nav, copia + ruta)
            if c1 != 200 or c2 != 200:
                print(f"NO CARGA {ruta}: original {c1}, copia {c2}")
                mal = 2
                continue
            f2 = {x.replace(h2, h1) for x in f2}
            pg = nav.new_page()
            zonas = [ZONAS[n] for n, v in enumerate(pg.evaluate(JS, [i1, i2])) if v > 150]
            pg.close()
            igual = not zonas and f1 == f2
            print(f"{'igual' if igual else 'DISTINTA'} {ruta}" + (f" | se ve distinto en: {', '.join(zonas)}" if zonas else ""))
            for t, s in (("falta en la copia", f1 - f2), ("solo en la copia", f2 - f1)):
                for x in sorted(s):
                    print(f"   {t}: {x}")
            mal = mal or (0 if igual else 1)
        nav.close()
    return mal


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
