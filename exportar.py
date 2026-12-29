"""Genera el cuadernillo en Word: con tus respuestas o en blanco para imprimir."""

from io import BytesIO

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Cm, Pt

import almacen
import contenido

LINEA = "_" * 72


def generar_docx(datos: dict | None = None, lleno: bool = True) -> bytes:
    """Arma el documento. Con `lleno=False` salen renglones vacíos en vez de respuestas."""
    doc = Document()
    _estilo(doc)
    perfil = datos["perfil"] if datos else almacen.datos_vacios()["perfil"]

    titulo = doc.add_heading(contenido.TITULO, level=0)
    titulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitulo = doc.add_paragraph(contenido.SUBTITULO)
    subtitulo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitulo.runs[0].italic = True
    doc.add_paragraph(f"Nombre: {perfil['nombre'] if lleno and perfil['nombre'] else LINEA}")

    _paso_valores(doc, perfil, lleno)
    _paso_personas(doc, perfil, lleno)
    _paso_lapida(doc, perfil, lleno)
    _paso_metas(doc, perfil, lleno)
    _paso_proposito(doc, perfil, lleno)
    _paso_traje(doc, perfil, lleno)
    _paso_acciones(doc, perfil, lleno)
    if lleno and datos and datos["registros"]:
        _anexo_registros(doc, datos)

    buffer = BytesIO()
    doc.save(buffer)
    return buffer.getvalue()


# ---------------------------------------------------------------------------
# Cada paso
# ---------------------------------------------------------------------------
def _paso_valores(doc, perfil, lleno):
    _encabezado(doc, contenido.PASOS[0])
    if lleno:
        valores = almacen.valores_de({"perfil": perfil})
        doc.add_paragraph("Mis valores: " + (", ".join(valores) if valores else "(sin responder)"))
        for valor in valores:
            _respuesta(doc, f"¿Por qué es importante para mí el valor «{valor}»?", perfil["por_que"].get(valor, ""), lleno=lleno)
        _respuesta(doc, "Mis fortalezas", perfil["fortalezas"], lleno=lleno)
    else:
        doc.add_paragraph("Valores para elegir (marca tres): " + ", ".join(contenido.VALORES) + ".")
        _respuesta(doc, "Un valor mío que no esté en la lista", "", lineas=1, lleno=False)
        for _ in range(3):
            _respuesta(doc, "Valor", "", lineas=1, lleno=False)
            _respuesta(doc, "¿Por qué es importante para mí?", "", lineas=3, lleno=False)
        _respuesta(doc, "Mis fortalezas", "", lineas=3, lleno=False)


def _paso_personas(doc, perfil, lleno):
    _encabezado(doc, contenido.PASOS[1])
    if lleno:
        personas = [p for p in perfil["personas"] if p.get("nombre", "").strip()]
        if not personas:
            doc.add_paragraph("(sin responder)")
        for persona in personas:
            doc.add_paragraph().add_run(f"{persona['nombre']}  ·  {persona.get('tipo', '')}").bold = True
            _respuesta(doc, "¿Qué principio de su vida quiero aplicar?", persona.get("principio", ""), lineas=2, lleno=True)
    else:
        for _ in range(3):
            _respuesta(doc, "Persona a emular (familia / histórica / pública / ficción)", "", lineas=1, lleno=False)
            _respuesta(doc, "¿Qué principio de su vida quiero aplicar?", "", lineas=2, lleno=False)


def _paso_lapida(doc, perfil, lleno):
    _encabezado(doc, contenido.PASOS[2])
    doc.add_paragraph("Fecha de fallecimiento: HOY")
    _respuesta(doc, "Nombre", perfil["nombre"], lineas=1, lleno=lleno)
    _respuesta(doc, "Fecha de nacimiento", perfil["nacimiento"] or "", lineas=1, lleno=lleno)
    _respuesta(doc, "Mi epitafio", perfil["epitafio"], lineas=2, lleno=lleno)
    _respuesta(doc, "¿Qué quiero que digan de mí en mi servicio memorial?", perfil["servicio"], lineas=4, lleno=lleno)


def _paso_metas(doc, perfil, lleno):
    _encabezado(doc, contenido.PASOS[3])
    for rol, etiqueta in contenido.ROLES.items():
        _respuesta(doc, f"Meta de {etiqueta.lower()}", perfil["metas"].get(rol, ""), lineas=2, lleno=lleno)


def _paso_proposito(doc, perfil, lleno):
    _encabezado(doc, contenido.PASOS[4])
    _respuesta(doc, "Mi propósito de vida", perfil["proposito"], lineas=4, lleno=lleno)
    _respuesta(doc, "Mi propósito en el trabajo (opcional)", perfil["proposito_trabajo"], lineas=3, lleno=lleno)
    _respuesta(doc, "¿Este propósito es más grande que yo? (sí / aún no)", _si_o_no(perfil["validacion"]["mas_grande"]), lineas=1, lleno=lleno)
    _respuesta(
        doc,
        "Al vivir hacia este propósito, ¿trataré a los demás como me gusta que me traten? (sí / aún no)",
        _si_o_no(perfil["validacion"]["trato"]),
        lineas=1,
        lleno=lleno,
    )


def _si_o_no(valor) -> str:
    return {True: "Sí", False: "Aún no", None: ""}[valor]


def _paso_traje(doc, perfil, lleno):
    _encabezado(doc, contenido.PASOS[5])
    textos = {
        "publicar": "Lo publiqué donde lo veo todos los días.",
        "recitar": "Puedo recitarlo de memoria.",
        "compartir": "Lo compartí con alguien cercano.",
    }
    for clave, texto in textos.items():
        marcado = lleno and perfil["compromisos"].get(clave)
        doc.add_paragraph(f"({'x' if marcado else '  '}) {texto}")
    _respuesta(doc, "¿Dónde lo voy a publicar? ¿Con quién lo voy a compartir?", perfil.get("donde_publicar", ""), lineas=2, lleno=lleno)


def _paso_acciones(doc, perfil, lleno):
    _encabezado(doc, contenido.PASOS[6])
    if lleno:
        metas = [m for m in perfil["metas_ser"] if m.get("ser", "").strip()]
        if not metas:
            doc.add_paragraph("(sin responder)")
        for meta in metas:
            doc.add_paragraph().add_run("Quiero ser: " + meta["ser"]).bold = True
            doc.add_paragraph("Cómo actúo (metas de hacer): " + (meta.get("hacer", "") or "(sin responder)"))
            doc.add_paragraph().add_run("Metas de acción").bold = True
            for accion in meta.get("acciones", []):
                doc.add_paragraph(accion, style="List Bullet")
    else:
        for _ in range(3):
            _respuesta(doc, "Meta de ser: quiero ser…", "", lineas=1, lleno=False)
            _respuesta(doc, "Metas de hacer: ¿cómo actúa esa persona?", "", lineas=1, lleno=False)
            _respuesta(doc, "Metas de acción (una por renglón)", "", lineas=3, lleno=False)


def _anexo_registros(doc, datos):
    doc.add_page_break()
    doc.add_heading("Anexo · Registro de días", level=1)
    tabla = doc.add_table(rows=1, cols=5)
    tabla.style = "Light Grid Accent 1"
    for celda, texto in zip(tabla.rows[0].cells, ("Fecha", "Energía (1-7)", "Viví mi propósito (1-7)", "SPACE (1-5)", "Nota")):
        celda.text = texto
    for dia, registro in sorted(datos["registros"].items()):
        space = [registro.get(k) for k in ("sueno", "presencia", "actividad", "creatividad", "alimentacion")]
        validos = [v for v in space if v is not None]
        fila = tabla.add_row().cells
        fila[0].text = dia
        fila[1].text = str(registro.get("energia") or "")
        fila[2].text = str(registro.get("alineacion") or "")
        fila[3].text = f"{sum(validos) / len(validos):.1f}" if validos else ""
        fila[4].text = (registro.get("nota") or "").replace("\n", " ")[:80]
    for fila in tabla.rows:
        for celda in fila.cells:
            for parrafo in celda.paragraphs:
                for run in parrafo.runs:
                    run.font.size = Pt(9)


# ---------------------------------------------------------------------------
# Ayudas
# ---------------------------------------------------------------------------
def _estilo(doc):
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    for seccion in doc.sections:
        seccion.left_margin = seccion.right_margin = Cm(2.2)
        seccion.top_margin = seccion.bottom_margin = Cm(2)


def _encabezado(doc, paso):
    doc.add_page_break()
    doc.add_heading(f"Paso {paso['numero']} · {paso['titulo']}", level=1)
    doc.add_paragraph(paso["idea"]).runs[0].italic = True
    doc.add_paragraph(paso["nota"])
    doc.add_paragraph(f"({paso['fuente']})").runs[0].font.size = Pt(9)


def _respuesta(doc, etiqueta, valor, lineas=3, lleno=True):
    """Etiqueta en negrita seguida de la respuesta, o de renglones vacíos."""
    doc.add_paragraph().add_run(etiqueta).bold = True
    texto = (valor or "").strip() if lleno else ""
    if texto:
        for renglon in texto.splitlines():
            doc.add_paragraph(renglon)
    else:
        _lineas(doc, lineas)


def _lineas(doc, cantidad):
    for _ in range(cantidad):
        doc.add_paragraph(LINEA)
