#!/usr/bin/env python3
"""z4-hook-quien.py — hook Stop: cada punto de «[n] Qué necesito de ti» empieza diciendo quién actúa.

Por qué (OK de Carlos, 31-dic-2026, opción a): en la lista [34] puse «Instalar el aviso de «resume preguntas» con los
cuatro pasos», sin decir quién. Carlos contestó «ok» creyendo que lo instalaba Claude y el aviso estuvo dos horas sin
instalar. Tercer «pregunta sin contexto» de diciembre (errores.md): una regla sola ya había fallado.
Regla que comprueba (z4-formato.md, «Cierre»): cada punto empieza, después de su número y de la letra de su bloque,
por «Tú:», «¿OK?», «Decide:» o «Dime:».

Desde el 1-ene-2027 (OK de Carlos) mira también que el punto que nombra un documento lleve su enlace: le pedí dos veces
actualizar el índice de Backups sin ponérselo. Medido ese día: 253 de 2.430 puntos hablaban de un documento sin enlace.

Mira solo la última lista de la respuesta (el último título «[n] Qué necesito de ti», fuera de código y de citas).
Si algún punto no empieza así, o debajo del título no hay lista, devuelve la respuesta UNA vez, diciendo cuáles.
Vale la lista con números («1. …») o con viñetas («- 1 (A): …»).
- `stop_hook_active`: deja terminar siempre; no puede entrar en bucle.
- Solo para el usuario `agent` (Zerebro): Zentralita comparte la política de /etc/claude-code.
- Si algo falla, deja terminar sin decir nada.
Límites: ve si hay un enlace, no si es el bueno ni si va al sitio exacto; no mira carpetas ni paneles; no sabe si la palabra elegida es la buena ni si la pregunta se entiende; no ve una pregunta fuera de la
lista ni una lista sin ese título.
Instalador: agent-hz498/scripts/z4-instala-hook-quien.sh.
"""
import json
import os
import pwd
import re
import sys

TITULO = re.compile(r"^[\s*#_]*\[\d+\]\s*Qué necesito de ti[\s*_:]*$", re.I)  # la línea es solo el título
ES_PUNTO = re.compile(r"^\s?(?:[-•+]\s+\S|\d+\s*[.)]\s+\S)")  # viñeta o número, sin sangría
PUNTO = re.compile(r"^\s?(?:[-•+]\s+)?(?:(\d+)\s*[.)]?\s*)?(?:\(\s*[A-Za-z]{1,6}\s*\)\s*)?[:.]?\s*(.*)$")
DOCUMENTO = re.compile(r"\b(?:documentos?|sugerencias?|índice|hoja|protocolo|historial)\b", re.I)
ENLACE = re.compile(r"https?://")
QUIEN = re.compile(r"^(?:Tú:|¿OK\?|Decide:|Dime:)")


def limpia(t):
    """La respuesta sin bloques de código, citas (>) ni asteriscos de negrita."""
    t = re.sub(r"```.*?(?:```|\Z)", "", t, flags=re.S)
    return [x.replace("*", "") for x in t.split("\n") if not x.lstrip().startswith(">")]


def puntos(lineas):
    """Los puntos de la última lista «[n] Qué necesito de ti»: [(número, texto)]; None si no hay título;
    [] si debajo del título no hay una lista."""
    ultimo = None
    for i, x in enumerate(lineas):
        if TITULO.match(x):
            ultimo = i
    if ultimo is None:
        return None
    r = []
    for x in lineas[ultimo + 1:]:
        if not x.strip():
            continue
        if ES_PUNTO.match(x):
            m = PUNTO.match(x)
            r.append((m.group(1) or str(len(r) + 1), m.group(2)))
        elif r and (x[:2] == "  " or x[:1] == "\t"):
            r[-1] = (r[-1][0], r[-1][1] + " " + x.strip())  # continuación de un punto
        else:
            break  # otro párrafo: se acabó la lista (o no la había)
    return r


def revisa(datos):
    if datos.get("stop_hook_active"):
        return None
    mensaje = datos.get("last_assistant_message") or ""
    if not isinstance(mensaje, str):
        return None
    ps = puntos(limpia(mensaje))
    if ps is None:
        return None
    como = ("Cada punto empieza, después de su número y de la letra de su bloque, por una de estas: «Tú:» (le toca a "
            "Carlos hacer algo: con la orden exacta), «¿OK?» (pides permiso para hacerlo tú), «Decide:» (elige entre "
            "opciones) o «Dime:» (necesitas un dato). Regla en z4-formato.md, «Cierre». Corrige solo la lista, sin "
            "repetir la respuesta.")
    if not ps:
        return ("z4-hook-quien: debajo de «Qué necesito de ti» no hay una lista numerada. Si no necesitas nada, quita el "
                "título; si necesitas algo, ponlo en puntos numerados. " + como)
    mal = [n for n, texto in ps if not QUIEN.match(texto.replace("_", "").strip())]
    sin = [n for n, texto in ps if DOCUMENTO.search(texto) and not ENLACE.search(texto)]
    avisos = []
    if mal:
        avisos.append(cuales(mal) + (" no dice" if len(mal) == 1 else " no dicen") + " quién actúa. " + como)
    if sin:
        avisos.append(cuales(sin) + (" habla" if len(sin) == 1 else " hablan") + " de un documento sin su enlace. Ponlo en "
                      "ese mismo punto, al sitio exacto (#heading=…): Carlos no tiene que buscarlo. Corrige solo la lista, "
                      "sin repetir la respuesta.")
    return "z4-hook-quien: en «Qué necesito de ti», " + " Además, ".join(avisos) if avisos else None


def cuales(ns):
    return ("el punto " if len(ns) == 1 else "los puntos ") + ", ".join(ns)


def main():
    try:
        if pwd.getpwuid(os.getuid()).pw_name != "agent":
            return
        r = revisa(json.load(sys.stdin))
    except Exception:
        return
    if r:
        print(json.dumps({"decision": "block", "reason": r}, ensure_ascii=False))


if __name__ == "__main__":
    main()
