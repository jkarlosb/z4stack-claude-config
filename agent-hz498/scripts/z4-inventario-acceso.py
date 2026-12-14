#!/usr/bin/env python3
"""Z4 (14-dic-2026): inventario de acceso SSH (tanda 0 del plan «acceso a todas las webs»). Solo lee.

Para cada destino:puerto de un TSV (columnas: nombre, estado, proveedor, destino, puerto, huella_hoja)
abre una conexión TCP desde aquí (IPv4), lee la versión que anuncia el servidor SSH y saca su huella
ED25519 con ssh-keyscan. No se autentica ni prueba usuarios. Los destinos repetidos (un servidor de
SiteGround con muchos sitios) se consultan una sola vez.

Los hostings compartidos (SiteGround, Hostinger, Dinahosting, IONOS webspace, hosting de OVH) NO se
sondean: el 14-dic-2026 este sondeo hizo que SiteGround bloqueara la IP de agent-hz498 en todos sus
servidores. En ellos se entra una sola vez, ya con la llave. Salen como «omitido (hosting compartido)».

Uso: python3 -I z4-inventario-acceso.py servidores.tsv > resultado.tsv
Salida (TSV): nombre, estado, proveedor, destino, puerto, resultado, version, ca_ok (OpenSSH >= 8.2,
necesario para la CA del Mac y la YubiKey), huella_ed25519, coincide_hoja.
"""
import concurrent.futures as cf
import csv
import re
import socket
import subprocess
import sys

TIEMPO = 6
COMPARTIDO = re.compile(r"siteground|sgvps\.net|hostinger|dinahosting|webspace|ovh hosting|hosting\.ovh\.net", re.I)


def compartido(r):
    return bool(COMPARTIDO.search(r["proveedor"] + " " + r["destino"]))


def sondear(destino, puerto):
    res = {"resultado": "", "version": "", "huella": ""}
    try:
        ip = socket.getaddrinfo(destino, puerto, socket.AF_INET, socket.SOCK_STREAM)[0][4][0]
    except socket.gaierror:
        res["resultado"] = "no resuelve"
        return res
    try:
        with socket.create_connection((ip, puerto), timeout=TIEMPO) as s:
            s.settimeout(TIEMPO)
            datos = b""
            while b"\n" not in datos and len(datos) < 512:
                trozo = s.recv(256)
                if not trozo:
                    break
                datos += trozo
        linea = datos.split(b"\n")[0].decode("ascii", "replace").strip()
        res["resultado"] = "responde" if linea.startswith("SSH-") else "responde sin SSH"
        res["version"] = linea[:80]
    except socket.timeout:
        res["resultado"] = "sin respuesta (timeout)"
        return res
    except ConnectionRefusedError:
        res["resultado"] = "rechaza la conexión"
        return res
    except OSError as e:
        res["resultado"] = f"error: {e.strerror or e}"
        return res
    if res["resultado"] == "responde":
        try:
            ks = subprocess.run(["ssh-keyscan", "-4", "-T", str(TIEMPO), "-t", "ed25519", "-p", str(puerto), destino],
                                capture_output=True, text=True, timeout=TIEMPO * 3)
            if ks.stdout.strip():
                fp = subprocess.run(["ssh-keygen", "-lf", "-"], input=ks.stdout, capture_output=True, text=True)
                m = re.search(r"SHA256:\S+", fp.stdout)
                res["huella"] = m.group(0) if m else ""
            else:
                res["huella"] = "(sin ED25519)"
        except subprocess.TimeoutExpired:
            res["huella"] = "(keyscan sin respuesta)"
    return res


def ca_ok(version):
    m = re.search(r"OpenSSH_(\d+)\.(\d+)", version)
    if not m:
        return "?"
    return "sí" if (int(m.group(1)), int(m.group(2))) >= (8, 2) else "no"


def main():
    with open(sys.argv[1], newline="") as f:
        filas = list(csv.DictReader(f, delimiter="\t"))
    filas = [r for r in filas if r["destino"].strip() and r["puerto"].strip()]
    destinos = sorted({(r["destino"].strip(), int(r["puerto"])) for r in filas if not compartido(r)})
    with cf.ThreadPoolExecutor(max_workers=10) as ex:
        resultados = dict(zip(destinos, ex.map(lambda d: sondear(*d), destinos)))
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["nombre", "estado", "proveedor", "destino", "puerto", "resultado", "version", "ca_ok", "huella_ed25519", "coincide_hoja"])
    for r in filas:
        clave = (r["destino"].strip(), int(r["puerto"]))
        x = resultados.get(clave, {"resultado": "omitido (hosting compartido)", "version": "", "huella": ""})
        hoja = r.get("huella_hoja", "").strip()
        coincide = "" if not hoja or not x["huella"].startswith("SHA256") else ("sí" if hoja == x["huella"] else "NO")
        w.writerow([r["nombre"], r["estado"], r["proveedor"], clave[0], clave[1], x["resultado"], x["version"],
                    ca_ok(x["version"]) if x["version"] else "", x["huella"], coincide])
    print(f"# {len(filas)} filas, {len(destinos)} destinos distintos", file=sys.stderr)


if __name__ == "__main__":
    main()
