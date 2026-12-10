#!/home/agent/.local/share/z4-navegador/bin/python
"""Captura una web como la ve una persona, en escritorio y en móvil (Carlos, 10-dic-2026).

Uso:  z4-captura.py URL [CARPETA_SALIDA]
Saca, para cada dispositivo, una captura de la página entera (PNG) y un informe corto:
código HTTP, título, errores de consola, peticiones fallidas (4xx/5xx) y, en móvil,
si hay desplazamiento horizontal (algo más ancho que la pantalla).

Montaje (agent-hz498, usuario agent, sin root; lo hizo la sesión de Zoho el 10-dic):
  entorno de Python ~/.local/share/z4-navegador (Playwright 1.65.2) y Chromium sin ventana en
  ~/.cache/ms-playwright. Librerías del sistema (Carlos, con sudo): libatk1.0-0t64
  libatk-bridge2.0-0t64 libxcomposite1 libxdamage1 libatspi2.0-0t64
"""
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

DISPOSITIVOS = {
    "escritorio": {"viewport": {"width": 1440, "height": 900}},
    "movil": "iPhone 14",
}


def bajar_hasta_el_final(page):
    """Recorre la página para que carguen las imágenes diferidas (lazy load)."""
    alto = page.evaluate("document.body.scrollHeight")
    y = 0
    while y < alto:
        y += 600
        page.evaluate(f"window.scrollTo(0, {y})")
        time.sleep(0.15)
        alto = page.evaluate("document.body.scrollHeight")
    page.evaluate("window.scrollTo(0, 0)")
    time.sleep(0.5)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    url = sys.argv[1]
    salida = Path(sys.argv[2] if len(sys.argv) > 2 else ".")
    salida.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        nav = p.chromium.launch()
        for nombre, conf in DISPOSITIVOS.items():
            opciones = p.devices[conf] if isinstance(conf, str) else conf
            ctx = nav.new_context(**opciones, locale="es-ES")
            page = ctx.new_page()
            consola, fallidas = [], []
            page.on("console", lambda m: consola.append(m.text[:200]) if m.type == "error" else None)
            page.on("response", lambda r: fallidas.append(f"{r.status} {r.url[:150]}") if r.status >= 400 else None)
            resp = page.goto(url, wait_until="networkidle", timeout=60000)
            bajar_hasta_el_final(page)
            page.wait_for_load_state("networkidle")
            png = salida / f"captura-{nombre}.png"
            page.screenshot(path=str(png), full_page=True)
            ancho = page.evaluate("[document.documentElement.scrollWidth, window.innerWidth]")
            print(f"== {nombre}: HTTP {resp.status if resp else '?'} · {page.title()!r}")
            print(f"   captura: {png} ({page.evaluate('document.body.scrollHeight')} px de alto)")
            print(f"   ancho del contenido / pantalla: {ancho[0]} / {ancho[1]}"
                  + ("  ← DESPLAZAMIENTO HORIZONTAL" if ancho[0] > ancho[1] + 1 else ""))
            print(f"   errores de consola: {len(consola)}" + "".join(f"\n     - {c}" for c in consola[:10]))
            print(f"   peticiones fallidas: {len(fallidas)}" + "".join(f"\n     - {f}" for f in fallidas[:10]))
            ctx.close()
        nav.close()


if __name__ == "__main__":
    main()
