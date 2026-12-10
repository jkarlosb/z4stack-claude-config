"""z4-zoho-consola.py — abre la consola de API de Zoho (api-console.zoho.com) con la sesión guardada de z4agente@ y saca
los tokens de OAuth del «Self Client» para la API de Site24x7. Sirve al vigía de webs caídas (z4-site24x7-vigia).

Uso (con el Python del navegador de agent-hz498, ~/.local/share/z4-navegador/bin/python -I):
  consola.py <dir_capturas> ver                          abre la consola y hace una captura
  consola.py <dir_capturas> token <x> <alcance> <desc> [<alcance2> <desc2>]
        saca un código por cada par y lo canjea: el 1.º va a ~/.config/z4-site24x7/zoho-oauth.json (lectura, permanente)
        y el 2.º a zoho-oauth-alta.json (para crear cosas; se revoca al terminar). Con Z4_DESTINO=<uno de los dos>
        saca solo ese. La descripción, solo letras, números y espacios: con «:» o «()» Zoho dice «Enter a valid description».

Reglas aprendidas el 10-dic-2026 (Zoho bloqueó la cuenta por muchas cargas: «exceeded maximum attempts»):
  - Una sola carga de página por ejecución; nada de probar a base de recargas. Probar antes contra una maqueta local.
  - Si pide confirmar la contraseña («Verify your identity»), se escribe la de ~/.config/z4-site24x7/zoho-login solo si
    la página es de Zoho, y si la rechaza se para.
  - Nunca imprime secretos: las cadenas largas salen como <OCULTO>.
Necesita ~/.config/z4-site24x7/zoho-estado.json (la sesión iniciada; la deja el inicio de sesión con código por correo).
"""
import os, sys, pathlib
from playwright.sync_api import sync_playwright

CFG = pathlib.Path.home() / ".config/z4-site24x7"
ESTADO = CFG / "zoho-estado.json"
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
PASO = sys.argv[2]

def foto(p, n):
    p.screenshot(path=str(OUT / f"{n}.png"), full_page=True)
    print(f"[{n}] {p.url} | {p.title()}", flush=True)

def anuncios(p):
    for texto in ("Remind me later", "Recordármelo más tarde", "Skip", "Omitir"):
        l = p.get_by_text(texto, exact=True)
        if l.count() and l.first.is_visible():
            l.first.click(); p.wait_for_load_state("networkidle"); p.wait_for_timeout(2000)
            print("ANUNCIO_SALTADO", texto, flush=True)

with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(storage_state=str(ESTADO), locale="es-ES", viewport={"width": 1280, "height": 900})
    p = ctx.new_page()
    p.goto("https://api-console.zoho.com/", wait_until="networkidle"); p.wait_for_timeout(2000)
    anuncios(p)
    if PASO == "ver":
        foto(p, "10-consola")
    elif PASO == "crear":
        boton = p.get_by_text("GET STARTED", exact=True)
        if boton.count():
            boton.first.click(); p.wait_for_load_state("networkidle"); p.wait_for_timeout(2000)
        foto(p, "11-tipos")
        p.get_by_text("Self Client", exact=True).first.click(); p.wait_for_timeout(2000)
        foto(p, "12-self-client")
        p.get_by_role("button", name="CREATE").first.click(); p.wait_for_timeout(2000)
        foto(p, "13-tras-crear")
        ok = p.get_by_role("button", name="OK")
        if ok.count() and ok.first.is_visible():
            ok.first.click(); p.wait_for_load_state("networkidle"); p.wait_for_timeout(3000)
        foto(p, "14-cliente")
    elif PASO == "token":
        # Una sola carga de la consola (la de arriba). Saca un código por cada par <alcance> <descripción> que se le pase
        # y lo canjea al momento: el 1.º va a zoho-oauth.json (lectura, permanente) y el 2.º a zoho-oauth-alta.json
        # (crear y borrar monitores; de un solo uso, se revoca al terminar el alta).
        import re, json, urllib.request, urllib.parse
        pares = list(zip(sys.argv[4::2], sys.argv[5::2]))
        p.wait_for_timeout(4000)
        if "exceeded maximum attempts" in p.inner_text("body"):
            print("BLOQUEADO", flush=True); b.close(); sys.exit(3)
        OCULTA = lambda s: re.sub(r"[0-9a-zA-Z.]{20,}", "<OCULTO>", s)
        VISIBLES = """() => [...document.querySelectorAll('input,textarea,select,button,li,a,span[onclick],div[onclick],[role=option],[role=button]')]
              .filter(e => e.offsetParent).map(e => [e.tagName, e.id, e.className.toString().slice(0,40), (e.innerText||e.value||'').slice(0,40)].join('|'))"""
        def vuelca(n):
            print(OCULTA(p.inner_text("body")), flush=True)
            for linea in p.evaluate(VISIBLES):
                print("EL", OCULTA(linea.replace("\n", " ")), flush=True)
            p.screenshot(path=str(OUT / f"{n}.png"))
        def en_cliente():
            try:
                p.locator("#id_secret_menu").wait_for(state="visible", timeout=6000); return True
            except Exception:
                return False
        # Zoho puede pedir otra vez la contraseña («Verify your identity», operación sensible; visto el 10-dic-2026).
        # Solo se escribe si la página es de Zoho, como mucho dos veces, y si la rechaza se para: nada de insistir.
        HOSTS_ZOHO = ("accounts.zoho.com", "api-console.zoho.com"); ESQUEMA = "https://"
        veces = [0]
        def reverifica():
            c = p.locator("#relogin_password_input")
            if not (c.count() and c.first.is_visible()):
                return False
            host = urllib.parse.urlparse(p.url).hostname or ""
            print("REVERIFICACION en", host, flush=True)
            if host not in HOSTS_ZOHO or not p.url.startswith(ESQUEMA):
                print("DOMINIO_NO_ESPERADO: no escribo la contraseña", flush=True); b.close(); sys.exit(5)
            veces[0] += 1
            if veces[0] > 2:
                print("REVERIFICACION_REPETIDA: paro", flush=True); b.close(); sys.exit(6)
            c.first.fill((CFG / "zoho-login").read_text().rstrip("\n"))
            p.locator("#reauth_button").click()
            try: p.wait_for_load_state("networkidle", timeout=20000)
            except Exception: pass
            p.wait_for_timeout(4000)
            c = p.locator("#relogin_password_input")
            if c.count() and c.first.is_visible():
                c.first.fill("")
                print("CONTRASENA_NO_ACEPTADA: paro", flush=True); vuelca("24-reverificacion"); b.close(); sys.exit(6)
            print("REVERIFICADO, ahora en", urllib.parse.urlparse(p.url).hostname, flush=True)
            return True
        # Entrar en el Self Client: por el texto, por su onclick (aunque algo lo tape) y, lo último, por posición.
        def entra():
            for intento in ("texto", "js", "posicion"):
                try:
                    if intento == "texto":
                        p.get_by_text("Self Client").filter(visible=True).first.click(timeout=8000)
                    elif intento == "js":
                        p.evaluate("() => { const e = document.querySelector('#selfclient'); if (e) e.click(); }")
                    else:
                        p.mouse.click(185, 216)
                except Exception:
                    pass
                print("ENTRAR_POR", intento, flush=True)
                if en_cliente():
                    return True
                c = p.locator("#relogin_password_input")
                if c.count() and c.first.is_visible():
                    return False
            return False
        reverifica()
        dentro = en_cliente() or entra()
        if not dentro and reverifica():
            dentro = en_cliente() or entra()
        if not dentro:
            print("SIN_PESTANAS", flush=True); vuelca("23-sin-pestanas"); b.close(); sys.exit(4)
        p.locator("#id_secret_menu").click(); p.wait_for_timeout(2000)
        if reverifica():
            if not en_cliente():
                entra()
            p.locator("#id_secret_menu").click(); p.wait_for_timeout(2000)
        cid = p.input_value("#clientid"); csec = p.input_value("#clientsec")
        print("CLIENTE_LEIDO", bool(cid), bool(csec), flush=True)
        COD = re.compile(r"\b1000\.[0-9a-f]{20,}\.[0-9a-f]{20,}\b")
        usados = set()
        def codigo(espera=1):
            # El código puede salir como texto o dentro de un campo del formulario. No vale uno ya canjeado.
            for _ in range(espera):
                campos = p.evaluate("() => [...document.querySelectorAll('input,textarea')].map(e => e.value || '').join('\\n')")
                for c in COD.findall(p.inner_text("body") + "\n" + campos):
                    if c not in usados:
                        usados.add(c); return c
                p.wait_for_timeout(1000)
            return None
        def genera(alcance, desc):
            p.get_by_text("Generate Code", exact=True).first.click(); p.wait_for_timeout(2000)
            p.locator("#scope_name").wait_for(state="visible", timeout=8000)
            p.fill("#scope_name", alcance); p.fill("#scope_desc", desc)
            p.click("#generate_code"); p.wait_for_timeout(2000)
            c = None
            if reverifica():
                # Tras confirmar, o sale el código o hay que volver al formulario y pulsar otra vez (una sola vez).
                c = codigo(5)
                if not c:
                    if not en_cliente():
                        entra()
                    p.get_by_text("Generate Code", exact=True).first.click(); p.wait_for_timeout(2000)
                    p.fill("#scope_name", alcance); p.fill("#scope_desc", desc)
                    p.click("#generate_code"); p.wait_for_timeout(2000)
            c = c or codigo(10)
            if not c:
                # Paso intermedio posible (elegir portal o confirmar): se pulsa su botón de crear, si lo hay
                # (nunca otra vez el del formulario, que sacaría otro código).
                for nombre in ("CREATE", "Create", "CONTINUE", "Continue"):
                    bt = p.get_by_role("button", name=nombre, exact=True).filter(visible=True)
                    for k in range(bt.count()):
                        if bt.nth(k).get_attribute("id") != "generate_code":
                            print("PASO_INTERMEDIO", nombre, flush=True)
                            bt.nth(k).click(); p.wait_for_timeout(2000); c = codigo(10); break
                    if c:
                        break
            return c
        def canjea(cod, alcance, destino):
            datos = urllib.parse.urlencode({"grant_type": "authorization_code", "client_id": cid,
                     "client_secret": csec, "code": cod}).encode()
            r = json.load(urllib.request.urlopen("https://accounts.zoho.com/oauth/v2/token", datos, timeout=30))
            if "refresh_token" not in r:
                print("TOKEN_ERROR", destino, r, flush=True); return False
            old = os.umask(0o077)
            (CFG / destino).write_text(json.dumps({"client_id": cid, "client_secret": csec,
                "refresh_token": r["refresh_token"], "access_token": r.get("access_token", ""),
                "scope": alcance, "accounts": "https://accounts.zoho.com", "api": "https://www.site24x7.com/api"}, indent=1))
            os.umask(old)
            print("TOKEN_OK", destino, {k: (v if k in ("api_domain", "token_type", "expires_in", "scope") else "<OCULTO>") for k, v in r.items()}, flush=True)
            return True
        DESTINOS = ("zoho-oauth.json", "zoho-oauth-alta.json")
        if os.environ.get("Z4_DESTINO") in DESTINOS:      # para pedir solo uno de los dos (p. ej. repetir el de alta)
            DESTINOS = (os.environ["Z4_DESTINO"],); pares = pares[:1]
        for i, (alcance, desc) in enumerate(pares[:2]):
            try:
                if i:
                    # Cerrar lo que haya dejado abierto el código anterior, sin recargar la página.
                    p.keyboard.press("Escape"); p.wait_for_timeout(1000)
                    for nombre in ("CLOSE", "Close", "DONE", "Done", "OK", "CANCEL", "Cancel"):
                        bt = p.get_by_role("button", name=nombre, exact=True).filter(visible=True)
                        if bt.count():
                            print("CIERRO", nombre, flush=True); bt.first.click(); p.wait_for_timeout(1500); break
                cod = genera(alcance, desc)
                if not cod:
                    print("SIN_CODIGO", DESTINOS[i], flush=True); vuelca(f"20-sin-codigo-{i + 1}"); break
                if not canjea(cod, alcance, DESTINOS[i]):
                    break
            except Exception as e:
                print("FALLO", DESTINOS[i], type(e).__name__, OCULTA(str(e))[:300].replace("\n", " "), flush=True)
                try: vuelca(f"20-fallo-{i + 1}")
                except Exception: pass
                break
    elif PASO == "texto":
        p.goto(sys.argv[3], wait_until="networkidle"); p.wait_for_timeout(3000)
        if len(sys.argv) > 4:
            p.get_by_text(sys.argv[4], exact=True).first.click(); p.wait_for_timeout(2000)
        import re
        t = p.inner_text("body")
        print(re.sub(r"[0-9a-fA-F.]{20,}", "<OCULTO>", t), flush=True)
        js = """() => [...document.querySelectorAll('input,textarea,select,button,[role=button],[contenteditable]')]
          .filter(e => e.offsetParent).map(e => [e.tagName, e.id, e.name||'', e.className.toString().slice(0,40),
          e.getAttribute('placeholder')||'', (e.innerText||'').slice(0,30), e.type||''].join('|'))"""
        for linea in p.evaluate(js):
            print("EL", linea, flush=True)
    old = os.umask(0o077); ctx.storage_state(path=str(ESTADO)); os.umask(old)
    b.close()
