import datetime as dt
import json

import pytest

import almacen


def test_guardar_y_leer_sin_perder_nada(tmp_path):
    ruta = tmp_path / "datos.json"
    datos = almacen.datos_vacios()
    datos["perfil"]["valores"] = ["Logro", "Pericia", "Vitalidad"]
    datos["perfil"]["por_que"]["Logro"] = "Me hace sentir capaz."
    datos["registros"]["2026-12-28"] = {"energia": 5, "sueno": 3, "nota": "Día con acentos: canción"}

    almacen.guardar(datos, ruta)

    assert almacen.cargar(ruta) == datos


def test_archivo_inexistente_devuelve_cuaderno_vacio(tmp_path):
    assert almacen.cargar(tmp_path / "no_existe.json") == almacen.datos_vacios()


def test_archivo_de_version_vieja_se_completa(tmp_path):
    ruta = tmp_path / "datos.json"
    ruta.write_text(
        json.dumps(
            {
                "version": 1,
                "perfil": {"proposito": "Para ayudar.", "compromisos": {"publicar": True}},
                "registros": {"2026-01-01": {"energia": 4}},
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    leido = almacen.cargar(ruta)

    assert leido["perfil"]["proposito"] == "Para ayudar."
    assert leido["perfil"]["donde_publicar"] == ""
    assert leido["perfil"]["compromisos"] == {"publicar": True, "recitar": False, "compartir": False}
    assert leido["perfil"]["metas_ser"] == []
    assert leido["versiones_proposito"] == []
    assert leido["registros"] == {"2026-01-01": {"energia": 4}}


@pytest.mark.parametrize("contenido", ["{esto no es json", "[1, 2, 3]"])
def test_archivo_danado_avisa_en_lugar_de_perderlo(tmp_path, contenido):
    ruta = tmp_path / "datos.json"
    ruta.write_text(contenido, encoding="utf-8")

    with pytest.raises(almacen.ErrorDeLectura):
        almacen.cargar(ruta)


def test_guardar_no_deja_archivos_temporales(tmp_path):
    datos = almacen.datos_vacios()
    ruta = tmp_path / "datos.json"

    almacen.guardar(datos, ruta)
    datos["perfil"]["nombre"] = "Irving"
    almacen.guardar(datos, ruta)

    assert [p.name for p in tmp_path.iterdir()] == ["datos.json"]
    assert almacen.cargar(ruta)["perfil"]["nombre"] == "Irving"


def test_el_archivo_se_puede_indicar_con_la_variable_de_entorno(tmp_path, monkeypatch):
    ruta = tmp_path / "otro.json"
    monkeypatch.setenv("PROPOSITO_DATOS", str(ruta))

    almacen.guardar(almacen.datos_vacios())

    assert ruta.exists()
    assert almacen.ruta_datos() == ruta


def test_versiones_del_proposito():
    datos = almacen.datos_vacios()

    assert almacen.registrar_version_proposito(datos, "Para ayudar.") is True
    assert almacen.registrar_version_proposito(datos, "Para ayudar.") is False
    assert almacen.registrar_version_proposito(datos, "  Para servir. ") is True

    assert [v["texto"] for v in datos["versiones_proposito"]] == ["Para ayudar.", "Para servir."]


def test_acciones_concretas_junta_y_no_repite():
    datos = almacen.datos_vacios()
    datos["perfil"]["metas_ser"] = [
        {"id": "a", "ser": "Ser un buen amigo", "hacer": "escucha", "acciones": ["Llamar a un amigo", "  Leer 20 minutos "]},
        {"id": "b", "ser": "Ser sano", "hacer": "", "acciones": ["Leer 20 minutos", "", "Caminar"]},
    ]

    assert almacen.acciones_concretas(datos) == ["Llamar a un amigo", "Leer 20 minutos", "Caminar"]


def test_valores_incluye_el_valor_propio():
    datos = almacen.datos_vacios()
    datos["perfil"]["valores"] = ["Logro"]
    datos["perfil"]["valor_propio"] = " Superación "

    assert almacen.valores_de(datos) == ["Logro", "Superación"]


def test_roles_con_meta():
    datos = almacen.datos_vacios()
    datos["perfil"]["metas"] = {"personal": "Ser sano", "familia": "  ", "trabajo": "Crecer", "comunidad": ""}

    assert almacen.roles_con_meta(datos) == ["personal", "trabajo"]


def test_completado_pasos():
    datos = almacen.datos_vacios()
    assert not any(almacen.completado_pasos(datos).values())

    datos["perfil"]["valores"] = ["Logro"]
    datos["perfil"]["personas"] = [{"id": "a", "nombre": "  ", "tipo": "", "principio": ""}]
    assert almacen.completado_pasos(datos)[1] is True
    assert almacen.completado_pasos(datos)[2] is False

    datos["perfil"]["personas"][0]["nombre"] = "Mi madre"
    datos["perfil"]["epitafio"] = "Perseverante"
    datos["perfil"]["metas"]["familia"] = "Ser apoyo"
    datos["perfil"]["proposito"] = "Para …"
    datos["perfil"]["compromisos"]["recitar"] = True
    datos["perfil"]["metas_ser"] = [{"id": "x", "ser": "Ser alegre", "hacer": "", "acciones": []}]

    assert all(almacen.completado_pasos(datos).values())


def test_racha():
    datos = almacen.datos_vacios()
    assert almacen.racha(datos, dt.date(2026, 12, 28)) == 0

    for dia in ("2026-12-25", "2026-12-26", "2026-12-27", "2026-12-20"):
        datos["registros"][dia] = {"energia": 5}

    assert almacen.racha(datos, dt.date(2026, 12, 27)) == 3  # hoy y los dos días anteriores
    assert almacen.racha(datos, dt.date(2026, 12, 28)) == 3  # hoy aún no: cuenta desde ayer
    assert almacen.racha(datos, dt.date(2026, 12, 29)) == 0
    assert almacen.racha(datos, dt.date(2026, 12, 21)) == 1


def test_tabla_de_registros():
    datos = almacen.datos_vacios()
    datos["registros"] = {
        "2026-12-27": {"energia": 6, "alineacion": 5, "sueno": 4, "presencia": 4, "actividad": 4, "creatividad": 2, "alimentacion": 4, "acciones_hechas": ["Leer"]},
        "2026-12-28": {"energia": 3, "sueno": 2, "tormenta": {"que": "golpe"}},
    }

    tabla = almacen.tabla_registros(datos)

    assert list(tabla.index) == ["2026-12-27", "2026-12-28"]
    assert list(tabla.columns) == [
        "Energia", "Alineacion", "Sueno", "Presencia", "Actividad", "Creatividad", "Alimentacion",
        "SPACE", "HorasSueno", "MinutosActividad", "MinutosPresencia", "Acciones", "Tormenta", "Nota",
    ]
    assert tabla.loc["2026-12-27", "SPACE"] == 3.6
    assert tabla.loc["2026-12-27", "Acciones"] == 1
    assert tabla.loc["2026-12-28", "SPACE"] == 2.0
    assert bool(tabla.loc["2026-12-28", "Tormenta"]) is True
    assert bool(tabla.loc["2026-12-27", "Tormenta"]) is False
