import contenido


def test_los_quince_valores_del_libro():
    assert contenido.VALORES == [
        "Logro", "Comunidad", "Creatividad", "Disfrute", "Pericia", "Independencia", "Amabilidad",
        "Relaciones", "Reputación", "Responsabilidad", "Seguridad", "Autocontrol", "Espiritualidad",
        "Tradición", "Vitalidad",
    ]
    assert set(contenido.AYUDA_VALORES) == set(contenido.VALORES)


def test_los_seis_pasos_del_libro_mas_el_del_curso():
    assert [paso["numero"] for paso in contenido.PASOS] == list(range(1, 8))
    for paso in contenido.PASOS:
        for campo in ("numero", "titulo", "corto", "fuente", "idea", "nota"):
            assert paso[campo], f"Falta {campo} en el paso {paso['numero']}"
    assert len({paso["corto"] for paso in contenido.PASOS}) == 7
    assert all("Finding Your Purpose" in paso["fuente"] for paso in contenido.PASOS[:6])


def test_los_consejos_de_cada_letra_de_space():
    esperados = {"S": 19, "P": 16, "A": 18, "C": 16, "E": 25}
    assert set(contenido.SPACE) == set(esperados)
    assert contenido.LETRAS_SPACE == list("SPACE")
    assert [contenido.SPACE[letra]["ingles"][0] for letra in contenido.LETRAS_SPACE] == list("SPACE")
    for letra, datos in contenido.SPACE.items():
        assert datos["letra"] == letra
        assert datos["resumen"].strip()
    for letra, cuantos in esperados.items():
        datos = contenido.SPACE[letra]
        consejos = [tip for _, tips in datos["consejos"] for tip in tips]
        assert len(consejos) == cuantos, letra
        assert len(set(consejos)) == cuantos, f"Consejos repetidos en {letra}"
        assert all(tip.strip() for tip in consejos)
        assert datos["por_que"] and datos["numeros"]


def test_las_dos_meditaciones_paso_a_paso():
    assert len(contenido.MED_RESPIRACION) == 7
    assert len(contenido.MED_BONDAD) == 9
    assert all(paso.strip() for paso in contenido.MED_RESPIRACION + contenido.MED_BONDAD)


def test_ejemplos_frases_y_ejercicios_completos():
    assert len(contenido.EJEMPLOS_PROPOSITOS) >= 10
    assert all(quien.strip() and texto.strip() for quien, texto in contenido.EJEMPLOS_PROPOSITOS)
    assert contenido.PROPOSITO_STRECHER in [texto for _, texto in contenido.EJEMPLOS_PROPOSITOS]

    assert len(contenido.FRASES) >= 15
    assert all(texto.strip() and fuente.strip() for texto, fuente in contenido.FRASES)

    assert len(contenido.LO_QUE_SABEMOS) == 8
    assert len(contenido.SER_EJEMPLOS) == 8
    assert len(contenido.HACER_EJEMPLOS) == 8
    assert len(contenido.ACCION_EJEMPLOS) == 8
    assert len(contenido.TORMENTAS["pasos"]) == 5

    for clave, ejercicio in contenido.EJERCICIOS.items():
        assert ejercicio["titulo"].strip() and ejercicio["texto"].strip() and ejercicio["fuente"].strip(), clave


def test_sin_caracteres_sueltos_ni_palabras_en_ingles():
    """Nada de guiones suaves, espacios dobles ni descuidos al traducir."""
    textos = []

    def _recolectar(valor):
        if isinstance(valor, str):
            textos.append(valor)
        elif isinstance(valor, dict):
            for v in valor.values():
                _recolectar(v)
        elif isinstance(valor, (list, tuple)):
            for v in valor:
                _recolectar(v)

    _recolectar({k: v for k, v in vars(contenido).items() if k.isupper()})
    for texto in textos:
        assert "\u00ad" not in texto, texto
        assert "\u200b" not in texto, texto
        assert "whether" not in texto, texto
