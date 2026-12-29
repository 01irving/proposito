"""Pruebas de humo de la app completa, con AppTest de Streamlit.

Cada prueba usa su propio archivo de datos (PROPOSITO_DATOS), así que nunca
toca el cuaderno de verdad.
"""

import datetime as dt
import json
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest
from streamlit.util import calc_md5

import almacen

APP = str(Path(__file__).resolve().parents[1] / "app.py")
HOY = dt.date.today().isoformat()


@pytest.fixture()
def archivo_datos(tmp_path, monkeypatch):
    ruta = tmp_path / "datos.json"
    monkeypatch.setenv("PROPOSITO_DATOS", str(ruta))
    return ruta


def _abrir(archivo_datos):
    app = AppTest.from_file(APP, default_timeout=60)
    return _ir_a(app, "inicio")


def _sin_errores(app, donde=""):
    assert not app.exception, (donde, [str(e.value) for e in app.exception])


RUTAS = {"inicio": "", "pasos": "pasos", "hoy": "hoy", "progreso": "progreso", "guia": "guia"}


def _ir_a(app, pagina):
    """Cambia de página como lo hace st.navigation: por el hash de su url_path.

    `AppTest.switch_page` calcula el hash a partir del nombre del archivo, que
    no es el que usa st.navigation, y por eso no cambiaba de página.
    """
    app._page_hash = calc_md5(RUTAS[pagina])
    app.run()
    _sin_errores(app, pagina)
    return app


def _guardados(archivo_datos):
    return json.loads(archivo_datos.read_text(encoding="utf-8"))


def _texto_todo(app):
    piezas = [m.value for m in app.markdown] + [i.value for i in app.info] + [s.value for s in app.success] + [t.value for t in app.title]
    return " ".join(piezas)


def _ir_a_paso(app, etiqueta):
    _ir_a(app, "pasos")
    app.radio(key="paso_activo").set_value(etiqueta).run()
    _sin_errores(app, etiqueta)
    numero = etiqueta.split(" · ")[0]
    assert app.header[0].value.startswith(f"Paso {numero} ·"), app.header[0].value
    return app


# ---------------------------------------------------------------------------
# Inicio y navegación
# ---------------------------------------------------------------------------
def test_inicio_de_un_cuaderno_vacio(archivo_datos):
    app = _abrir(archivo_datos)

    assert "Todavía no has escrito tu propósito" in _texto_todo(app)
    assert app.metric[0].value == "—"


def test_todas_las_paginas_abren(archivo_datos):
    app = _abrir(archivo_datos)
    for pagina in ("pasos", "hoy", "progreso", "guia", "inicio"):
        _ir_a(app, pagina)
        assert app.title[0].value, pagina


def test_las_flechas_cambian_de_paso(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a(app, "pasos")
    assert "Paso 1" in app.header[0].value

    app.button(key="paso_siguiente").click().run()
    assert "Paso 2" in app.header[0].value
    app.button(key="paso_anterior").click().run()
    assert "Paso 1" in app.header[0].value
    _sin_errores(app)


# ---------------------------------------------------------------------------
# Los pasos
# ---------------------------------------------------------------------------
def test_paso_1_guarda_valores(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a(app, "pasos")

    app.multiselect(key="p1_valores").set_value(["Logro", "Pericia", "Vitalidad"]).run()
    app.text_area(key="p1_porque_Logro").set_value("Me hace sentir capaz.").run()
    app.text_area(key="p1_fortalezas").set_value("Constancia").run()
    app.button(key="p1_guardar").click().run()

    _sin_errores(app)
    assert any("Paso 1 guardado" in s.value for s in app.success)
    perfil = _guardados(archivo_datos)["perfil"]
    assert perfil["valores"] == ["Logro", "Pericia", "Vitalidad"]
    assert perfil["por_que"]["Logro"] == "Me hace sentir capaz."
    assert perfil["fortalezas"] == "Constancia"


def test_paso_1_muestra_el_valor_propio(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a(app, "pasos")

    app.text_input(key="p1_propio").set_value("Superación").run()
    app.text_area(key="p1_porque_Superación").set_value("Seguir creciendo.").run()
    app.button(key="p1_guardar").click().run()

    _sin_errores(app)
    assert _guardados(archivo_datos)["perfil"]["por_que"]["Superación"] == "Seguir creciendo."


def test_paso_2_guarda_personas(archivo_datos):
    datos = almacen.datos_vacios()
    datos["perfil"]["personas"] = [{"id": "a1", "nombre": "", "tipo": "Familia", "principio": ""}]
    almacen.guardar(datos, archivo_datos)
    app = _abrir(archivo_datos)
    _ir_a_paso(app, "2 · Emular")

    app.text_input(key="p2_nombre_a1").set_value("Mi madre").run()
    app.selectbox(key="p2_tipo_a1").set_value("Personaje público").run()
    app.text_area(key="p2_principio_a1").set_value("Su fortaleza").run()
    app.button(key="p2_guardar").click().run()

    _sin_errores(app)
    assert _guardados(archivo_datos)["perfil"]["personas"] == [
        {"id": "a1", "nombre": "Mi madre", "tipo": "Personaje público", "principio": "Su fortaleza"}
    ]


def test_paso_2_agrega_y_quita(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a_paso(app, "2 · Emular")

    app.button(key="p2_agregar").click().run()
    assert len([b for b in app.button if b.label == "Quitar"]) == 1
    app.button(key="p2_agregar").click().run()
    assert len([b for b in app.button if b.label == "Quitar"]) == 2
    app.button(key="p2_agregar").click().run()
    assert len([b for b in app.button if b.label == "Quitar"]) == 3
    _sin_errores(app)


def test_paso_3_guarda_la_lapida(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a_paso(app, "3 · Lápida")

    app.text_input(key="p3_nombre").set_value("Irving").run()
    app.text_area(key="p3_epitafio").set_value("Perseverante").run()
    app.text_area(key="p3_servicio").set_value("Que fue un buen amigo.").run()
    app.button(key="p3_guardar").click().run()

    _sin_errores(app)
    perfil = _guardados(archivo_datos)["perfil"]
    assert perfil["nombre"] == "Irving"
    assert perfil["epitafio"] == "Perseverante"
    assert perfil["servicio"] == "Que fue un buen amigo."
    assert perfil["nacimiento"] is None


def test_paso_4_guarda_metas_por_rol(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a_paso(app, "4 · Metas")

    app.text_area(key="p4_familia").set_value("Ser apoyo para los míos.").run()
    app.text_area(key="p4_trabajo").set_value("Crecer cada día.").run()
    app.button(key="p4_guardar").click().run()

    _sin_errores(app)
    assert _guardados(archivo_datos)["perfil"]["metas"]["familia"] == "Ser apoyo para los míos."


def test_paso_5_guarda_el_proposito_y_aparece_en_inicio(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a_paso(app, "5 · Propósito")

    app.text_area(key="p5_proposito").set_value("Para ayudar a las personas a vivir mejor.").run()
    app.radio(key="p5_grande").set_value("Sí").run()
    app.button(key="p5_guardar").click().run()

    _sin_errores(app)
    datos = _guardados(archivo_datos)
    assert datos["perfil"]["proposito"] == "Para ayudar a las personas a vivir mejor."
    assert datos["perfil"]["validacion"]["mas_grande"] is True
    assert datos["perfil"]["validacion"]["trato"] is None
    assert len(datos["versiones_proposito"]) == 1

    _ir_a(app, "inicio")
    _sin_errores(app)
    assert "Para ayudar a las personas a vivir mejor." in _texto_todo(app)


def test_cambiar_el_proposito_guarda_una_version(archivo_datos):
    datos = almacen.datos_vacios()
    datos["perfil"]["proposito"] = "Para ayudar."
    almacen.guardar(datos, archivo_datos)
    app = _abrir(archivo_datos)
    _ir_a_paso(app, "5 · Propósito")

    app.text_area(key="p5_proposito").set_value("Para ayudar y disfrutar.").run()
    app.button(key="p5_guardar").click().run()
    assert len(_guardados(archivo_datos)["versiones_proposito"]) == 1

    app.button(key="p5_guardar").click().run()
    assert len(_guardados(archivo_datos)["versiones_proposito"]) == 1, "Guardar lo mismo no crea otra versión"


def test_desde_paso_6_se_vuelve_al_5(archivo_datos):
    datos = almacen.datos_vacios()
    datos["perfil"]["proposito"] = "Para ayudar."
    almacen.guardar(datos, archivo_datos)
    app = _abrir(archivo_datos)
    _ir_a_paso(app, "6 · Vestirlo")

    app.button(key="p6_cambiar").click().run()

    _sin_errores(app)
    assert "Paso 5" in app.header[0].value


def test_paso_6_guarda_compromisos(archivo_datos):
    datos = almacen.datos_vacios()
    datos["perfil"]["proposito"] = "Para ayudar."
    almacen.guardar(datos, archivo_datos)
    app = _abrir(archivo_datos)
    _ir_a_paso(app, "6 · Vestirlo")

    app.checkbox(key="p6_publicar").check().run()
    app.text_input(key="p6_donde").set_value("En el espejo del baño").run()
    app.button(key="p6_guardar").click().run()

    _sin_errores(app)
    perfil = _guardados(archivo_datos)["perfil"]
    assert perfil["compromisos"]["publicar"] is True
    assert perfil["compromisos"]["recitar"] is False
    assert perfil["donde_publicar"] == "En el espejo del baño"


def test_paso_7_da_acciones_al_registro_diario(archivo_datos):
    datos = almacen.datos_vacios()
    datos["perfil"]["metas_ser"] = [{"id": "m1", "ser": "", "hacer": "", "acciones": []}]
    almacen.guardar(datos, archivo_datos)
    app = _abrir(archivo_datos)
    _ir_a_paso(app, "7 · Acciones")

    app.text_input(key="p7_ser_m1").set_value("Ser un buen amigo").run()
    app.text_input(key="p7_hacer_m1").set_value("escucha, generoso").run()
    app.text_area(key="p7_acciones_m1").set_value("Llamar a un amigo\nLeer 20 minutos\n").run()
    app.button(key="p7_guardar").click().run()

    _sin_errores(app)
    assert _guardados(archivo_datos)["perfil"]["metas_ser"][0] == {
        "id": "m1", "ser": "Ser un buen amigo", "hacer": "escucha, generoso", "acciones": ["Llamar a un amigo", "Leer 20 minutos"]
    }

    app.button(key="p7_agregar").click().run()
    assert len([b for b in app.button if b.label == "Quitar"]) == 2
    _sin_errores(app)

    _ir_a(app, "hoy")
    assert app.multiselect(key=f"h_acciones_{HOY}").options == ["Llamar a un amigo", "Leer 20 minutos"]


# ---------------------------------------------------------------------------
# Día a día
# ---------------------------------------------------------------------------
def test_registro_diario_se_guarda_y_llena_progreso(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a(app, "hoy")

    app.slider(key=f"h_energia_{HOY}").set_value(6).run()
    app.slider(key=f"h_sueno_{HOY}").set_value(4).run()
    app.slider(key=f"h_alineacion_{HOY}").set_value(5).run()
    app.checkbox(key=f"h_entusiasta_{HOY}").check().run()
    app.text_area(key=f"h_nota_{HOY}").set_value("Buen día").run()
    app.button(key=f"h_guardar_{HOY}").click().run()

    _sin_errores(app)
    registro = _guardados(archivo_datos)["registros"][HOY]
    assert registro["energia"] == 6
    assert registro["sueno"] == 4
    assert registro["alineacion"] == 5
    assert registro["entusiasmado"] is True
    assert registro["horas_sueno"] is None
    assert registro["tormenta"] is None
    assert registro["nota"] == "Buen día"

    _ir_a(app, "progreso")
    _sin_errores(app)
    assert str(app.metric[0].value) == "1"
    assert app.metric[1].value == "1 día"
    fecha = dt.date.today().strftime("%d/%m/%Y")
    assert any(m.value.startswith("| Fecha |") and fecha in m.value for m in app.markdown)

    _ir_a(app, "inicio")
    assert app.metric[0].value == "6 / 7"


def test_tormenta_del_dia(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a(app, "hoy")

    app.toggle(key=f"h_tormenta_{HOY}").set_value(True).run()
    assert app.radio(key=f"h_torcomo_{HOY}").options == ["Amenaza", "Reto"]
    app.text_area(key=f"h_torque_{HOY}").set_value("Una mala noticia").run()
    app.radio(key=f"h_torcomo_{HOY}").set_value("Reto").run()
    app.text_area(key=f"h_torpersistir_{HOY}").set_value("Seguir con mi consulta").run()
    app.button(key=f"h_guardar_{HOY}").click().run()

    _sin_errores(app)
    assert _guardados(archivo_datos)["registros"][HOY]["tormenta"] == {
        "que": "Una mala noticia", "como": "Reto", "cambiar": "", "persistir": "Seguir con mi consulta"
    }


def test_progreso_sin_dias_lo_dice(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a(app, "progreso")

    _sin_errores(app)
    assert "Aún no hay días registrados" in _texto_todo(app)


# ---------------------------------------------------------------------------
# Guía
# ---------------------------------------------------------------------------
def test_guia_responde(archivo_datos):
    app = _abrir(archivo_datos)
    _ir_a(app, "guia")

    app.text_area(key="g_ladrillo").set_value("pisapapeles\nmaceta\npeso para ejercitar").run()
    assert str(app.metric[0].value) == "3"

    app.text_input(key="g_obsesion").set_value("subir seguidores").run()
    app.button(key="g_lapida_boton").click().run()

    _sin_errores(app)
    assert "subir seguidores" in _texto_todo(app)
    assert len(app.tabs) >= 5
