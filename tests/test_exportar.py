from io import BytesIO

from docx import Document

import almacen
import exportar


def _texto(docx: bytes) -> str:
    return "\n".join(parrafo.text for parrafo in Document(BytesIO(docx)).paragraphs)


def _cuaderno_con_respuestas():
    datos = almacen.datos_vacios()
    perfil = datos["perfil"]
    perfil["nombre"] = "Irving"
    perfil["valores"] = ["Logro", "Responsabilidad"]
    perfil["por_que"] = {"Logro": "Me hace sentir capaz."}
    perfil["fortalezas"] = "Constancia"
    perfil["personas"] = [{"id": "a", "nombre": "Mi madre", "tipo": "Familia", "principio": "Su fortaleza"}]
    perfil["epitafio"] = "Perseverante"
    perfil["servicio"] = "Que fue un buen amigo"
    perfil["metas"] = {"personal": "Ser sano", "familia": "", "trabajo": "Crecer cada día", "comunidad": ""}
    perfil["proposito"] = "Para ayudar a las personas a vivir mejor."
    perfil["proposito_trabajo"] = "Ser un nutriólogo íntegro."
    perfil["validacion"] = {"mas_grande": True, "trato": False}
    perfil["compromisos"] = {"publicar": True, "recitar": False, "compartir": False}
    perfil["metas_ser"] = [{"id": "x", "ser": "Ser un buen amigo", "hacer": "escucha, generoso", "acciones": ["Llamar a un amigo", "Leer 20 minutos"]}]
    datos["registros"] = {"2026-12-28": {"energia": 6, "alineacion": 5, "sueno": 4, "nota": "Buen día"}}
    return datos


def test_cuadernillo_lleno_trae_las_respuestas():
    texto = _texto(exportar.generar_docx(_cuaderno_con_respuestas(), lleno=True))

    for esperado in (
        "Irving", "Logro", "Responsabilidad", "Me hace sentir capaz.", "Constancia", "Mi madre", "Su fortaleza",
        "Perseverante", "Que fue un buen amigo", "Ser sano", "Crecer cada día",
        "Para ayudar a las personas a vivir mejor.", "Ser un nutriólogo íntegro.",
        "Quiero ser: Ser un buen amigo", "Llamar a un amigo",
    ):
        assert esperado in texto, esperado
    assert "Cómo actúo (metas de hacer): escucha, generoso" in texto
    assert "(x) Lo publiqué donde lo veo todos los días." in texto
    assert "(  ) Puedo recitarlo de memoria." in texto


def test_cuadernillo_en_blanco_tiene_renglones_y_no_respuestas():
    texto = _texto(exportar.generar_docx(_cuaderno_con_respuestas(), lleno=False))

    assert texto.count(exportar.LINEA) >= 20
    assert "Irving" not in texto
    assert "Para ayudar a las personas a vivir mejor." not in texto
    assert "Perseverante" not in texto


def test_ambos_traen_los_siete_pasos_y_la_lista_de_valores():
    for lleno in (True, False):
        documento = Document(BytesIO(exportar.generar_docx(lleno=lleno)))
        titulos = [p.text for p in documento.paragraphs if p.style.name.startswith("Heading") or p.style.name == "Title"]
        assert titulos[0] == "Mi Propósito"
        assert len(titulos) == 8
        assert titulos[1].startswith("Paso 1") and titulos[-1].startswith("Paso 7")
        texto = _texto(exportar.generar_docx(lleno=lleno))
        if not lleno:
            assert "Logro" in texto and "Vitalidad" in texto


def test_anexo_de_registros_cuando_hay_dias():
    documento = Document(BytesIO(exportar.generar_docx(_cuaderno_con_respuestas(), lleno=True)))
    encabezados = [p.text for p in documento.paragraphs if p.style.name == "Heading 1"]

    assert "Anexo · Registro de días" in encabezados
    assert len(documento.tables) == 1
    assert documento.tables[0].rows[1].cells[0].text == "2026-12-28"
    assert documento.tables[0].rows[1].cells[1].text == "6"


def test_sin_datos_genera_un_cuadernillo():
    vacio = almacen.datos_vacios()
    assert len(exportar.generar_docx()) > 1000
    assert len(exportar.generar_docx(vacio, lleno=True)) > 1000
    assert vacio["perfil"]["proposito"] == ""
