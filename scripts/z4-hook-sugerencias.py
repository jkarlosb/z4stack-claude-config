#!/usr/bin/env python3
"""z4-hook-sugerencias.py — hook PostToolUse y PostToolUseFailure: que Claude nunca lea a medias un Google Doc sin darse cuenta.

Por qué (Aida y Carlos, 18 y 20-dic-2026): con permiso de lector, Google no enseña las sugerencias sin
aceptar y no avisa. `agent-claudina@` es Cloud Identity Free: en las unidades compartidas, una carpeta o la
unidad solo le dan lector; ve las sugerencias solo en los archivos que se le comparten uno a uno como
comentadora. Carlos, 20-dic-2026: «es TAN importante… haz algo para que nunca lo olvides».

- read_doc con `suggestionsViewMode` = PREVIEW_WITHOUT_SUGGESTIONS → aviso: decirlo y pedir a Carlos
  comentador de ESE archivo.
- read_doc o read_file_content sin acceso (permiso denegado o no encontrado) → aviso: pedir a Carlos
  comentador de ese archivo.
- read_file_content / download_file_content de un Doc → recordatorio: no enseña sugerencias ni avisa;
  antes de basar algo en él, read_doc y mirar suggestionsViewMode.
- read_doc que no puede abrir el documento por tamaño (tiempo agotado, servicio no disponible) → aviso con la
  orden exacta de z4-gdocs-gigante.py. (Carlos, 24-dic-2026: di por bueno un apaño teniendo la vía en la skill.)
Hasta el 24-dic-2026 el aviso de «sin acceso» no saltaba nunca (0 avisos en 77 lecturas fallidas de ese día) porque
el patrón no reconocía «Document not found or unavailable». Un fallo llega por PostToolUseFailure (texto en `error`)
y, medido ese día, también por PostToolUse: el aviso sale dos veces. Se dejan los dos, porque la documentación de
Claude Code solo garantiza el segundo para «some failed calls».
El 27-dic-2026 el aviso no salió con «Item not found», el texto del conector de Drive, y recomendé un sitio para
documentar sin haber abierto el documento (Carlos: «No decidas ni me recomiendes si no has visto todo»).
Nunca bloquea: solo añade contexto. Si algo falla, sale con 0 sin decir nada.
"""
import json
import re
import sys
from pathlib import Path

RESULTADOS = Path.home() / ".claude" / "projects"
SKILL = "skill `z4-google-docs`, viñeta «Sugerencias y permiso de lector»"

LECTOR = ("⚠ AVISO z4-hook-sugerencias: este Google Doc lo has leído SIN SUGERENCIAS (permiso de lector, "
          "suggestionsViewMode = PREVIEW_WITHOUT_SUGGESTIONS). Puede faltar lo último que se ha escrito. Antes "
          "de basar nada en él: dilo («leído sin sugerencias, puede faltar algo») y pide a Carlos (nunca a Aida) "
          "que te comparta ESE ARCHIVO como Comentador, no la carpeta: en las unidades compartidas una carpeta "
          "solo te da lector. " + SKILL + ".")
SIN_ACCESO = ("⚠ AVISO z4-hook-sugerencias: no tienes acceso a este documento. Pide a Carlos (nunca a Aida) que "
              "te comparta ESE ARCHIVO como Comentador, no la carpeta ni como lector. Hasta leerlo, NO recomiendes ni "
              "decidas nada que dependa de él, tampoco avisando de que no lo has leído: di qué falta y para. "
              + SKILL + ".")
RECORDATORIO = ("Recordatorio z4-hook-sugerencias: read_file_content y la descarga no enseñan las sugerencias "
                "ni avisan si eres lectora. Si es un Google Doc y vas a basar en él una respuesta o una decisión, "
                "read_doc una vez y mira suggestionsViewMode. " + SKILL + ".")

GIGANTE = ("⚠ AVISO z4-hook-sugerencias: el conector no puede abrir este documento, casi siempre por tamaño. Reintenta UNA "
           "vez y, si vuelve a fallar, léelo con `python3 ~/claude-config/scripts/z4-gdocs-gigante.py {id}` (con "
           "`--titulos`, solo los títulos con su enlace). Si responde «Sin acceso», pide a Carlos que comparta ESE "
           "documento como Comentador con la cuenta que dice el script. No des por buena la exportación de Drive ni "
           "otro apaño sin decírselo a Carlos. Skill `z4-google-docs`, viñeta «Documento que el conector no puede abrir».")

NO_ABRE = re.compile(r"timed? ?out|currently unavailable|DEADLINE_EXCEEDED|connection (?:closed|reset)|\b50[0234]\b", re.I)
ID = re.compile(r"[\w-]{20,80}")
SIN_PERMISO = re.compile(r"PERMISSION_DENIED|Document not found or unavailable|does not have permission|insufficient ?permissions?|"
                         r"\b403\b|NOT_FOUND|(?:File|Item) not found|Requested entity was not found", re.I)
MODO = re.compile(r'\\*"suggestionsViewMode\\*"\s*:\s*\\*"([A-Z_]+)')
FICHERO = re.compile(r"(/[^\s\"']+/tool-results/[^\s\"']+\.txt)")


def texto_completo(s):
    """Si la respuesta era demasiado grande, el harness la guarda en un fichero: léelo (solo bajo ~/.claude/projects)."""
    m = FICHERO.search(s)
    if not m:
        return s
    p = Path(m.group(1))
    try:
        if p.resolve().is_relative_to(RESULTADOS.resolve()) and p.is_file():
            return s + p.read_text(errors="replace")
    except OSError:
        pass
    return s


def aviso(datos):
    herramienta = datos.get("tool_name", "")
    fallo = datos.get("error")
    s = json.dumps(datos.get("tool_response", "") if fallo is None else fallo, ensure_ascii=False)
    if herramienta.endswith("Google_Docs__read_doc"):
        s = texto_completo(s)
        # Solo el campo de la respuesta (va antes del cuerpo), nunca el texto del documento: un doc puede
        # hablar de PREVIEW_WITHOUT_SUGGESTIONS (20-dic-2026: falso aviso en Agentes IA por su propia entrada).
        m = MODO.search(s)
        if m:
            return LECTOR if m.group(1) == "PREVIEW_WITHOUT_SUGGESTIONS" else None
        if len(s) < 1500 and SIN_PERMISO.search(s):
            return SIN_ACCESO
        if len(s) < 1500 and NO_ABRE.search(s):
            doc = str((datos.get("tool_input") or {}).get("documentId", ""))
            return GIGANTE.format(id=doc if ID.fullmatch(doc) else "<ID del documento>")
        return None
    if herramienta.endswith(("Google_Drive__read_file_content", "Google_Drive__download_file_content")):
        if len(s) < 1500 and SIN_PERMISO.search(s):  # los errores son cortos; un doc puede hablar de un 403
            return SIN_ACCESO
        return RECORDATORIO if fallo is None else None
    return None


def main():
    try:
        datos = json.load(sys.stdin)
        texto = aviso(datos)
        evento = "PostToolUseFailure" if datos.get("hook_event_name") == "PostToolUseFailure" else "PostToolUse"
    except Exception:  # un hook de aviso nunca debe romper la sesión
        return 0
    if texto:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": evento, "additionalContext": texto}},
                         ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
