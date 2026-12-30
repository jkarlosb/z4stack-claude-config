#!/home/agent/.local/share/z4-navegador/bin/python
"""Lista todas las páginas de una web recorriendo sus enlaces internos, con un navegador de verdad.

Uso:  z4-web-paginas.py URL [--max N] [--espera S] [--inseguro]

Para qué (Carlos, 23-dic-2026): antes de revisar o comparar una web, saber qué páginas tiene de verdad.
En la revisión de muriblat.com del 23-dic solo se leyeron las páginas enlazadas desde la portada y se
quedó fuera «Servicios de control de plagas», a la que solo se llega desde un botón de otra página.

- Va con Chromium sin interfaz (Playwright, el entorno de z4-captura.py): la protección de SiteGround
  corta las conexiones de curl con UA de navegador, y un navegador real pasa.
- Recorre en anchura desde URL, solo el mismo dominio, sin ficheros (imágenes, PDF…), sin wp-admin ni
  wp-content y sin URLs con «?». Quita el «#…» y normaliza la barra final.
- Por defecto, como máximo 60 páginas y 1 s entre cargas (webs de terceros: las mínimas cargas).
- --inseguro: acepta certificados caducados o no válidos (p. ej. una web antigua sin renovar).
- Carga cada página saltándose la caché del hosting (añade «?nc=<hora>»; 23-dic-2026: la caché de
  SiteGround servía una versión antigua de los servicios de reformas de muriblat.com) y dice en la
  4.ª columna si la respuesta venía de caché (cabeceras x-proxy-cache, x-cache, cf-cache-status).
Salida: una línea por página, «código<TAB>URL<TAB>título<TAB>caché», y al final el recuento y, si las hay, las que no dan 200. Sale con 1 si se
corta por --max (puede haber más páginas) y con 2 si la URL de inicio no carga.
"""
import argparse
import sys
import time
import urllib.parse as up

from playwright.sync_api import sync_playwright

FICHEROS = (".jpg", ".jpeg", ".png", ".gif", ".svg", ".webp", ".pdf", ".zip", ".mp4", ".css", ".js", ".xml")


def normaliza(href, dominio):
    u = up.urlparse(href.split("#")[0])
    if u.scheme not in ("http", "https") or u.netloc.lower() != dominio:
        return None
    ruta = u.path or "/"
    if u.query or any(x in ruta for x in ("/wp-admin", "/wp-content", "/wp-json")) or ruta.lower().endswith(FICHEROS):
        return None
    if not ruta.endswith("/") and "." not in ruta.rsplit("/", 1)[-1]:
        ruta += "/"
    return f"{u.scheme}://{dominio}{ruta}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("url")
    ap.add_argument("--max", type=int, default=60)
    ap.add_argument("--espera", type=float, default=1.0)
    ap.add_argument("--inseguro", action="store_true")
    a = ap.parse_args()
    dominio = up.urlparse(a.url).netloc.lower()
    if not dominio:
        sys.exit("URL sin dominio: " + a.url)
    inicio = normaliza(a.url, dominio) or a.url
    cola, vistas, n, cortado = [inicio], set(), 0, False
    rotas = []
    with sync_playwright() as p:
        nav = p.chromium.launch()
        pg = nav.new_context(locale="es-ES", ignore_https_errors=a.inseguro).new_page()
        while cola:
            if n >= a.max:
                cortado = True
                break
            u = cola.pop(0)
            if u in vistas:
                continue
            vistas.add(u)
            try:
                r = pg.goto(f"{u}?nc={time.time_ns()}", wait_until="domcontentloaded", timeout=60000)
            except Exception as e:  # noqa: BLE001 - se informa y se sigue con las demás
                rotas.append(f"ERROR {u}")
                print(f"ERROR\t{u}\t{str(e).splitlines()[0][:120]}")
                if n == 0:
                    nav.close()
                    sys.exit(2)
                n += 1
                continue
            n += 1
            final = normaliza(pg.url.split("?nc=")[0], dominio)
            if final:
                vistas.add(final)
            h = r.headers if r else {}
            cache = ",".join(f"{k}={h[k]}" for k in ("x-proxy-cache", "x-cache", "cf-cache-status") if k in h) or "-"
            if not r or r.status != 200:
                rotas.append(f"{r.status if r else '?'} {u}")
            print(f"{r.status if r else '?'}\t{u}\t{pg.title()}\t{cache}", flush=True)
            for h in pg.eval_on_selector_all("a[href]", "e => e.map(x => x.href)"):
                h = normaliza(h, dominio)
                if h and h not in vistas and h not in cola:
                    cola.append(h)
            time.sleep(a.espera)
        nav.close()
    print(f"# {n} páginas{' (cortado por --max: puede haber más)' if cortado else ''}")
    if rotas:  # 30-dic-2026: un 404 en la 2.ª línea de 30 pasó sin contarse (política de privacidad de Corner Salud)
        print(f"# OJO, {len(rotas)} no dan 200, dilo en la respuesta: " + " | ".join(rotas))
    sys.exit(1 if cortado else 0)


if __name__ == "__main__":
    main()
