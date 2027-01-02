#!/usr/bin/env python3
"""Busca fechas futuras en un texto (CLAUDE.md global, sección I: «Fechas, siempre de `date`»).

Uso como orden: lee de stdin y escribe las líneas que llevan una fecha posterior a hoy
(hora de Madrid). Sale con 0 siempre: solo avisa, porque hay fechas futuras correctas
(plazos, caducidades). Lo usan sync.sh y z4-gdocs-entrada.py.

Formatos: 16-dic, 16-dic-2026, 16 dic 2026, 16/12/2026 y 2026-12-16. Sin año se toma el
año actual (en diciembre, «5-ene» sin año no avisa: se prefiere callar a avisar de más) y, si
así queda a más de 180 días, es del año pasado y tampoco avisa (en enero, «31-dic»; 2-ene-2027).

Con --horas avisa también de una hora futura (21:46, o 22:0x, que cuenta como 22:00) que va detrás
de la fecha de hoy en la misma línea: cada hora se toma con la fecha más cercana que la precede.
Lo usa z4_trozos.py (Carlos, 18-dic-2026: escribí «22:0x» a las 21:46).
Con --solo-horas, solo eso: lo usa z4_trozos.py --solo-pendientes para parar la subida, porque
esos trozos no los ve Carlos (19-dic-2026: «19-dic, 04:1x» escrito a las 03:53 subió sin aviso).
"""
import datetime
import re
import sys
import zoneinfo

MESES = {m: i for i, m in enumerate(
    "ene feb mar abr may jun jul ago sep oct nov dic".split(), start=1)}
_MES = "|".join(MESES)
PATRONES = [
    # 16-dic, 16-dic-2026, 16 dic 2026 (no dentro de una palabra)
    (re.compile(rf"(?<![\w/-])(\d{{1,2}})[- ]({_MES})(?:[- ](\d{{4}}))?(?![a-zñ])", re.I), "dma"),
    # 16/12/2026
    (re.compile(r"(?<![\d/])(\d{1,2})/(\d{1,2})/(\d{4})(?![\d/])"), "dmA"),
    # 2026-12-16
    (re.compile(r"(?<![\d-])(\d{4})-(\d{2})-(\d{2})(?![\d-])"), "Amd"),
]


def hoy():
    return datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Madrid")).date()


HORA = re.compile(r"(?<![\d:])([01]?\d|2[0-3]):([0-5])(\d|x)(?!\d|:\d)", re.I)  # «04:1x:» sí; «03:50:39», no


def ahora():
    return datetime.datetime.now(zoneinfo.ZoneInfo("Europe/Madrid")).replace(tzinfo=None)


def fechas(linea, anio):
    """Devuelve las fechas válidas que aparecen en la línea."""
    return [(lit, f) for _, lit, f in _fechas_pos(linea, anio)]


def _fechas_pos(linea, anio):
    """Como fechas(), con la posición de cada una en la línea, en orden."""
    out = []
    for patron, forma in PATRONES:
        for m in patron.finditer(linea):
            try:
                if forma == "dma":
                    d, mes, a = int(m[1]), MESES[m[2].lower()], int(m[3] or anio)
                elif forma == "dmA":
                    d, mes, a = int(m[1]), int(m[2]), int(m[3])
                else:
                    a, mes, d = int(m[1]), int(m[2]), int(m[3])
                out.append((m.start(), m[0], datetime.date(a, mes, d)))
            except ValueError:
                pass  # 31-feb, 2026-13-01…: no es una fecha
    return sorted(out)


def futuras(texto, dia=None):
    """Lista de (número de línea, fecha tal cual, línea) con una fecha posterior a `dia`."""
    dia = dia or hoy()
    res = []
    for n, linea in enumerate(texto.splitlines(), start=1):
        for literal, f in fechas(linea, dia.year):
            if f > dia and not (re.search(r"\d{4}", literal) is None and (f - dia).days > 180):
                res.append((n, literal, linea))
    return res


def horas_futuras(texto, momento=None):
    """Lista de (número de línea, hora tal cual, línea) con una hora posterior a `momento` que va detrás
    de una fecha de ese mismo día (la más cercana que la precede en la línea)."""
    momento = momento or ahora()
    res = []
    for n, linea in enumerate(texto.splitlines(), start=1):
        fs = _fechas_pos(linea, momento.year)
        for m in HORA.finditer(linea):
            antes = [f for p, _, f in fs if p < m.start()]
            if not antes or antes[-1] != momento.date():
                continue
            minuto = int(m[2]) * 10 + (0 if m[3].lower() == "x" else int(m[3]))
            if datetime.time(int(m[1]), minuto) > momento.time():
                res.append((n, m[0], linea))
    return res


def main():
    texto = sys.stdin.read()
    a = sys.argv[1:]
    if "--solo-horas" in a:
        avisos = horas_futuras(texto)
    else:
        avisos = futuras(texto) + (horas_futuras(texto) if "--horas" in a else [])
    for n, literal, linea in sorted(avisos, key=lambda x: x[0]):
        corta = linea.strip()
        if len(corta) > 160:
            i = max(corta.find(literal) - 60, 0)
            corta = ("…" if i else "") + corta[i:i + 160] + "…"
        print(f"  {literal}: {corta}")


if __name__ == "__main__":
    main()
