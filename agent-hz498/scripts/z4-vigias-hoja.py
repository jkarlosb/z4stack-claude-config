#!/usr/bin/env python3
"""z4-vigias-hoja.py — convierte la salida de `z4-vigias-lista.py --json` en un XLSX con las pestañas
Léeme, Vigías y Hooks, para cargarlo en la hoja de Drive «Vigías y hooks - Z4 STUDIOS» sin copiar nada a mano.

Por qué (2-ene-2027, Carlos: «una hoja de vigías y hooks, una pestaña para cada tipo… debemos tener un control
si queremos escalabilidad»): copiar 40 filas a mano en la hoja es justo el fallo que la hoja quiere evitar.

Uso:
    python3 -I z4-vigias-lista.py --json > lista.json
    python3 -I z4-vigias-hoja.py lista.json salida.xlsx
Después, desde un chat: subir salida.xlsx a Drive con el conector (se convierte en hoja), copiar sus pestañas a
la hoja oficial (`copy_sheet_to_another_spreadsheet`), borrar las pestañas viejas y renombrar las nuevas.

Solo lee el JSON y escribe el XLSX. Sin dependencias: el XLSX se monta con zipfile; todas las celdas son texto
(así Sheets no convierte fechas ni números). No sobrescribe un fichero que ya existe.
"""
import json
import sys
import zipfile
from xml.sax.saxutils import escape

HOJA = "https://docs.google.com/spreadsheets/d/1XXgFZ5ADNUnrlfrDKjFOLkci0UqGncOWIPRj38Tyn_U/edit"
AGENTES_IA = "https://docs.google.com/document/d/1ZICqQ_DnyNSl8lPTvXpEElSV5Y6vWB9pK7h9sBOA6z4/edit"


def leeme(d):
    r = d["resumen"]
    return [
        ["Vigías y hooks - Z4 STUDIOS", ""],
        ["Qué es", "El control de todo lo automático de Claudina en el servidor agent-hz498: los vigías (programas "
                   "que miran algo cada cierto tiempo y avisan, casi siempre por Telegram) y los hooks (controles que "
                   "Claude Code ejecuta solo en cada chat)."],
        ["Por qué existe", "Carlos, 2-ene-2027: «debes actualizar la lista de vigias, si la hay y si no crearla, en "
                           "la docu de Z4»; «creo que deberia ser una hoja de vigias y hooks, una pestaña para cada "
                           "tipo… debemso tener un control si queremos escalabilidad»."],
        ["No se escribe a mano", "Las pestañas Vigías y Hooks las genera el script z4-vigias-lista.py (repo "
                                 "claude-config, agent-hz498/scripts/) leyendo systemd y la política de Claude Code "
                                 "del servidor, y las carga z4-vigias-hoja.py. Lo que se cambie aquí a mano se pierde "
                                 "en la siguiente carga. «Dónde avisa y a quién» y «Documentado en» salen de "
                                 "z4-vigias-notas.tsv (mismo sitio): se corrigen allí."],
        ["Cuándo se regenera", "Cada vez que se monta, cambia o para un vigía o un hook."],
        ["Qué mirar", "Estado «parado» o «sin efecto»; «Instalado igual que el repo» = NO (lo instalado no es lo del "
                      "repo); celdas «por rellenar»."],
        ["Qué no cubre", "Los avisos de una sola fecha (recordatorios: solo su recuento, abajo), los temporizadores "
                         "de Zentralita (usuario telegram_agent) y las alertas que viven en otros servidores."],
        ["Documentación", "Agentes IA → «Vigías y hooks»: " + AGENTES_IA],
        ["Esta hoja", HOJA],
        ["Última carga", d["generado"]],
        ["Resumen", "%s vigías: %s en marcha, %s parados, %s plantillas · %s filas de hooks: %s activas, %s sin "
                    "efecto, %s con el script sin encontrar · distintos del repo: %s · no están en el repo: %s · "
                    "celdas por rellenar: %s · avisos de una fecha excluidos: %s (%s) · sin poder leer: %s"
                    % (r["vigias"], r["vigias_en_marcha"], r["vigias_parados"], r["vigias_plantilla"],
                       r["hooks_filas"], r["hooks_activos"], r["hooks_sin_efecto"], r["hooks_script_no_encontrado"],
                       r["no_igual_al_repo"], r["no_esta_en_el_repo"], r["celdas_por_rellenar"],
                       r["avisos_con_fecha_excluidos"], r["avisos_con_fecha_detalle"], r["no_leido"])],
        ["Chats IA usados", "2-ene-2027 · Carlos (Claude) · Claude Code · «Zerebro autónomo - gerente de pendientes "
                            "y Zeguridad · a182c952» · https://claude.ai/code/session_01RiKWLnA9sPDaZzJc9k1Led · "
                            "id local a182c952-c491-5d98-bc2b-bc7f89757ac4"],
    ]


def columna(n):
    s = ""
    while True:
        n, resto = divmod(n, 26)
        s = chr(65 + resto) + s
        if n == 0:
            return s
        n -= 1


def limpio(v):
    """Texto válido en XML 1.0 (sin caracteres de control)."""
    return "".join(c for c in str(v) if c in "\t\n" or ord(c) >= 32)


def hoja_xml(filas):
    x = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
         '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>']
    for i, fila in enumerate(filas, 1):
        x.append('<row r="%d">' % i)
        for j, v in enumerate(fila):
            x.append('<c r="%s%d" t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>'
                     % (columna(j), i, escape(limpio(v))))
        x.append("</row>")
    x.append("</sheetData></worksheet>")
    return "".join(x)


def main():
    if len(sys.argv) != 3:
        sys.stderr.write(__doc__)
        return 3
    with open(sys.argv[1], encoding="utf-8") as h:
        d = json.load(h)
    pestanas = [("Léeme", leeme(d)), ("Vigías", d["vigias"]), ("Hooks", d["hooks"])]
    for nombre, filas in pestanas[1:]:
        if len(filas) < 2 or len({len(f) for f in filas}) != 1:
            sys.stderr.write("ERROR: la pestaña %s viene vacía o con filas de distinto ancho\n" % nombre)
            return 1
    n = range(1, len(pestanas) + 1)
    ficheros = {
        "[Content_Types].xml":
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="xml" ContentType="application/xml"/>'
            '<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.'
            'spreadsheetml.sheet.main+xml"/>'
            + "".join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-'
                      'officedocument.spreadsheetml.worksheet+xml"/>' % i for i in n) + "</Types>",
        "_rels/.rels":
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
            'officeDocument" Target="xl/workbook.xml"/></Relationships>',
        "xl/workbook.xml":
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
            'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets>'
            + "".join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>' % (escape(p[0]), i, i)
                      for i, p in zip(n, pestanas)) + "</sheets></workbook>",
        "xl/_rels/workbook.xml.rels":
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            + "".join('<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/'
                      'relationships/worksheet" Target="worksheets/sheet%d.xml"/>' % (i, i) for i in n)
            + "</Relationships>",
    }
    for i, (_, filas) in zip(n, pestanas):
        ficheros["xl/worksheets/sheet%d.xml" % i] = hoja_xml(filas)
    with open(sys.argv[2], "xb") as salida, zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED) as z:
        for nombre, texto in ficheros.items():
            z.writestr(nombre, texto)
    print("%s: %s" % (sys.argv[2], ", ".join("%s %d filas" % (p[0], len(p[1])) for p in pestanas)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
