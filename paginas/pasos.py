"""Los pasos: el formato guiado del libro, un paso a la vez."""

import datetime as dt
import uuid

import streamlit as st

import almacen
import contenido
from ui import botones_exportar, caja_proposito, css, datos, guardar_y_avisa, lapida, lista_citas

OPCIONES = [paso["corto"] for paso in contenido.PASOS]
TIPOS_PERSONA = ["Familia", "Figura histórica", "Personaje público", "Personaje de ficción"]


def main() -> None:
    css()
    cuaderno = datos()
    perfil = cuaderno["perfil"]

    st.title("Los pasos")
    st.caption("Sigue el orden. Cada paso se guarda con su botón; cambia de paso con las flechas o tocando el número.")

    hechos = almacen.completado_pasos(cuaderno)
    actual = _preparar_paso()

    izquierda, _, derecha = st.columns([1, 2, 1])
    if izquierda.button("← Anterior", disabled=actual == 0, use_container_width=True, key="paso_anterior"):
        st.session_state.paso_activo = OPCIONES[actual - 1]
        actual -= 1
    if derecha.button("Siguiente →", disabled=actual == len(OPCIONES) - 1, use_container_width=True, key="paso_siguiente"):
        st.session_state.paso_activo = OPCIONES[actual + 1]
        actual += 1

    def etiqueta(opcion: str) -> str:
        return ("✅ " if hechos[OPCIONES.index(opcion) + 1] else "") + opcion

    # Una fila de opciones en vez de st.pills: se ve igual y las pruebas de
    # Streamlit 1.45 sí saben manejarla. El valor inicial ya quedó en
    # sesión (ver _preparar_paso), por eso no se indica index.
    st.radio("Paso", OPCIONES, index=None, format_func=etiqueta, horizontal=True, key="paso_activo", label_visibility="collapsed")
    elegido = st.session_state.get("paso_activo")
    actual = OPCIONES.index(elegido) if elegido in OPCIONES else actual
    st.session_state.paso_guardado = actual

    paso = contenido.PASOS[actual]
    st.header(f"Paso {paso['numero']} · {paso['titulo']}")
    st.caption(paso["fuente"])
    st.markdown(f"> {paso['idea']}")
    st.markdown(paso["nota"])
    st.divider()

    {
        1: _paso1,
        2: _paso2,
        3: _paso3,
        4: _paso4,
        5: _paso5,
        6: _paso6,
        7: _paso7,
    }[paso["numero"]](cuaderno)


def _preparar_paso() -> int:
    """Índice del paso que debe verse en esta corrida.

    El valor de un widget no se puede cambiar después de crearlo en la misma
    corrida, así que los botones que piden saltar a otro paso (como «Cambiar
    mi propósito») dejan la instrucción en `ir_a_paso` y aquí se aplica antes
    de dibujar las píldoras.
    """
    if "ir_a_paso" in st.session_state:
        st.session_state.paso_activo = OPCIONES[st.session_state.pop("ir_a_paso")]
    if st.session_state.get("paso_activo") not in OPCIONES:
        guardado = st.session_state.get("paso_guardado", 0)
        st.session_state.paso_activo = OPCIONES[guardado] if 0 <= guardado < len(OPCIONES) else OPCIONES[0]
    return OPCIONES.index(st.session_state.paso_activo)


# ---------------------------------------------------------------------------
# Paso 1 · Valores
# ---------------------------------------------------------------------------
def _paso1(cuaderno: dict) -> None:
    perfil = cuaderno["perfil"]
    with st.expander("¿Qué significa cada valor?"):
        for valor in contenido.VALORES:
            st.markdown(f"**{valor}** — {contenido.AYUDA_VALORES[valor]}")

    elegidos = st.multiselect(
        "Tus tres valores",
        contenido.VALORES,
        default=[v for v in perfil["valores"] if v in contenido.VALORES],
        max_selections=3,
        key="p1_valores",
    )
    propio = st.text_input("Un valor tuyo que no esté en la lista (opcional)", value=perfil["valor_propio"], key="p1_propio")

    st.markdown("**¿Por qué es importante cada valor para ti?**")
    st.caption("Piénsalo o, mejor aún, escríbelo: qué te permite, un momento en que te dio propósito, con quién lo aprendiste.")
    por_que = {}
    for valor in list(elegidos) + ([propio.strip()] if propio.strip() else []):
        por_que[valor] = st.text_area(
            f"¿Por qué es importante «{valor}»?",
            value=perfil["por_que"].get(valor, ""),
            key=f"p1_porque_{valor}",
            height=110,
        )

    fortalezas = st.text_area(
        "Tus fortalezas: ¿en qué eres bueno? ¿Qué hay en ti que te enorgullece?",
        value=perfil["fortalezas"],
        key="p1_fortalezas",
        height=110,
    )

    if st.button("Guardar paso 1", type="primary", key="p1_guardar"):
        perfil["valores"] = list(elegidos)
        perfil["valor_propio"] = propio.strip()
        # Lo escrito para un valor se conserva aunque hoy no lo tenga elegido.
        guardado = dict(perfil["por_que"])
        guardado.update({v: t.strip() for v, t in por_que.items() if t.strip()})
        perfil["por_que"] = guardado
        perfil["fortalezas"] = fortalezas.strip()
        guardar_y_avisa("Paso 1 guardado.")


# ---------------------------------------------------------------------------
# Paso 2 · Personas a emular
# ---------------------------------------------------------------------------
def _paso2(cuaderno: dict) -> None:
    perfil = cuaderno["perfil"]
    if "p2_personas" not in st.session_state:
        st.session_state.p2_personas = [dict(p) for p in perfil["personas"]]
    personas = st.session_state.p2_personas

    if not personas:
        st.info("Agrega a una o varias personas: de tu familia, figuras históricas, personajes públicos o de ficción.")

    for persona in personas:
        pid = persona["id"]
        with st.container(border=True):
            c1, c2, c3 = st.columns([3, 2, 1])
            c1.text_input("Nombre", value=persona.get("nombre", ""), key=f"p2_nombre_{pid}")
            tipo = persona.get("tipo")
            c2.selectbox("¿Quién es?", TIPOS_PERSONA, index=TIPOS_PERSONA.index(tipo) if tipo in TIPOS_PERSONA else 0, key=f"p2_tipo_{pid}")
            c3.markdown("<div style='height: 1.9rem'></div>", unsafe_allow_html=True)
            quitar = c3.button("Quitar", key=f"p2_quitar_{pid}")
            st.text_area(
                "¿Qué principio de su vida quieres aplicar a la tuya?",
                value=persona.get("principio", ""),
                key=f"p2_principio_{pid}",
                height=90,
            )
            if quitar:
                st.session_state.p2_personas = [p for p in personas if p["id"] != pid]
                st.rerun()

    if st.button("＋ Agregar persona", key="p2_agregar"):
        personas.append({"id": uuid.uuid4().hex[:8], "nombre": "", "tipo": TIPOS_PERSONA[0], "principio": ""})
        st.rerun()

    if st.button("Guardar paso 2", type="primary", key="p2_guardar", disabled=not personas):
        nuevas = []
        for persona in personas:
            pid = persona["id"]
            nuevas.append(
                {
                    "id": pid,
                    "nombre": st.session_state[f"p2_nombre_{pid}"].strip(),
                    "tipo": st.session_state[f"p2_tipo_{pid}"],
                    "principio": st.session_state[f"p2_principio_{pid}"].strip(),
                }
            )
        st.session_state.p2_personas = [dict(p) for p in nuevas]
        perfil["personas"] = [dict(p) for p in nuevas]
        guardar_y_avisa("Paso 2 guardado.")


# ---------------------------------------------------------------------------
# Paso 3 · La prueba de la lápida
# ---------------------------------------------------------------------------
def _paso3(cuaderno: dict) -> None:
    perfil = cuaderno["perfil"]
    st.caption("La fecha de fallecimiento es hoy: eso es lo que da urgencia. Escribe cómo quieres que te recuerden.")

    c1, c2 = st.columns(2)
    nombre = c1.text_input("Tu nombre", value=perfil["nombre"], key="p3_nombre")
    nacimiento = c2.date_input("Fecha de nacimiento", value=_fecha(perfil["nacimiento"]), format="DD/MM/YYYY", key="p3_nacimiento")

    epitafio = st.text_area(
        "Mi epitafio",
        value=perfil["epitafio"],
        key="p3_epitafio",
        height=100,
        placeholder="Perseverante, buen amigo, buscó la superación…",
    )
    servicio = st.text_area(
        "¿Qué quieres que digan de ti en tu servicio memorial?",
        value=perfil["servicio"],
        key="p3_servicio",
        height=150,
    )
    lapida(nombre, nacimiento.strftime("%d/%m/%Y") if nacimiento else "—", epitafio)

    if st.button("Guardar paso 3", type="primary", key="p3_guardar"):
        perfil["nombre"] = nombre.strip()
        perfil["nacimiento"] = nacimiento.isoformat() if nacimiento else None
        perfil["epitafio"] = epitafio.strip()
        perfil["servicio"] = servicio.strip()
        guardar_y_avisa("Paso 3 guardado.")


def _fecha(iso: str | None):
    if not iso:
        return None
    try:
        return dt.date.fromisoformat(iso)
    except ValueError:
        return None


# ---------------------------------------------------------------------------
# Paso 4 · Metas que más importan
# ---------------------------------------------------------------------------
def _paso4(cuaderno: dict) -> None:
    perfil = cuaderno["perfil"]
    st.caption("Escribe una meta por área, empezando con «Para…» o «Ser…». Deja en blanco lo que aún no tengas claro.")
    with st.expander("Propósitos de otras personas, para inspirarte"):
        lista_citas(contenido.EJEMPLOS_PROPOSITOS)

    nuevas = {}
    for rol, etiqueta in contenido.ROLES.items():
        nuevas[rol] = st.text_area(
            f"Meta {etiqueta.lower()}",
            value=perfil["metas"].get(rol, ""),
            key=f"p4_{rol}",
            height=100,
            placeholder="Para …",
        )

    if st.button("Guardar paso 4", type="primary", key="p4_guardar"):
        perfil["metas"] = {rol: texto.strip() for rol, texto in nuevas.items()}
        guardar_y_avisa("Paso 4 guardado.")


# ---------------------------------------------------------------------------
# Paso 5 · Mi propósito de vida
# ---------------------------------------------------------------------------
def _paso5(cuaderno: dict) -> None:
    perfil = cuaderno["perfil"]
    st.caption("Detente un momento. Repasa tus valores (1), tus personas (2), tu lápida (3) y tus metas (4), y escribe una sola declaración que las abarque.")
    with st.expander("Ejemplos para inspirarte"):
        lista_citas(contenido.EJEMPLOS_PROPOSITOS[:6])

    proposito = st.text_area("Mi propósito de vida", value=perfil["proposito"], key="p5_proposito", height=220, placeholder="Para …")
    trabajo = st.text_area("Mi propósito en el trabajo (opcional)", value=perfil["proposito_trabajo"], key="p5_trabajo", height=120)

    st.markdown("**¿El traje queda bien?**")
    c1, c2 = st.columns(2)
    grande = c1.radio("¿Este propósito es más grande que yo?", ["Sí", "Aún no"], index=_indice(perfil["validacion"]["mas_grande"]), horizontal=True, key="p5_grande")
    trato = c2.radio(
        "Al vivir hacia él, ¿trataré a los demás como me gusta que me traten?",
        ["Sí", "Aún no"],
        index=_indice(perfil["validacion"]["trato"]),
        horizontal=True,
        key="p5_trato",
    )

    if st.button("Guardar paso 5", type="primary", key="p5_guardar"):
        perfil["proposito"] = proposito.strip()
        perfil["proposito_trabajo"] = trabajo.strip()
        perfil["validacion"] = {"mas_grande": _respuesta(grande), "trato": _respuesta(trato)}
        nueva_version = bool(proposito.strip()) and almacen.registrar_version_proposito(cuaderno, proposito)
        guardar_y_avisa("Paso 5 guardado. Ahora posees la declaración más importante de tu vida.")
        if nueva_version:
            st.balloons()

    versiones = cuaderno["versiones_proposito"]
    if len(versiones) > 1:
        with st.expander(f"Versiones anteriores de mi propósito ({len(versiones) - 1})"):
            for version in reversed(versiones[:-1]):
                st.markdown(f"**{version['fecha']}**  \n{version['texto']}")


def _indice(valor) -> int | None:
    return None if valor is None else (0 if valor else 1)


def _respuesta(eleccion: str | None) -> bool | None:
    return None if eleccion is None else eleccion == "Sí"


# ---------------------------------------------------------------------------
# Paso 6 · Vestir el traje
# ---------------------------------------------------------------------------
def _paso6(cuaderno: dict) -> None:
    perfil = cuaderno["perfil"]
    if not perfil["proposito"].strip():
        st.warning("Todavía no has escrito tu propósito. Hazlo primero en el paso 5.")
        if st.button("Ir al paso 5", key="p6_ir5"):
            st.session_state.ir_a_paso = 4
            st.rerun()
        return

    caja_proposito(perfil["proposito"])
    if perfil["proposito_trabajo"].strip():
        st.caption("En el trabajo")
        caja_proposito(perfil["proposito_trabajo"])

    st.markdown("**Marca lo que ya hiciste:**")
    c1, c2, c3 = st.columns(3)
    publicar = c1.checkbox("Lo publiqué donde lo veo todos los días", value=perfil["compromisos"]["publicar"], key="p6_publicar")
    recitar = c2.checkbox("Puedo recitarlo de memoria", value=perfil["compromisos"]["recitar"], key="p6_recitar")
    compartir = c3.checkbox("Lo compartí con alguien cercano", value=perfil["compromisos"]["compartir"], key="p6_compartir")
    donde = st.text_input("¿Dónde lo vas a publicar? ¿Con quién lo vas a compartir?", value=perfil.get("donde_publicar", ""), key="p6_donde")

    if st.button("Guardar paso 6", type="primary", key="p6_guardar"):
        perfil["compromisos"] = {"publicar": publicar, "recitar": recitar, "compartir": compartir}
        perfil["donde_publicar"] = donde.strip()
        guardar_y_avisa("Paso 6 guardado.")

    st.divider()
    st.markdown("#### Llévalo contigo")
    st.caption("El cuadernillo en Word sirve para imprimirlo y pegarlo donde lo veas todos los días.")
    botones_exportar(cuaderno)

    st.divider()
    st.markdown("**¿No queda bien? Cámbialo.** Tu propósito es elástico: puedes refinarlo, actualizarlo, ampliarlo o rehacerlo cuando quieras.")
    if st.button("Cambiar mi propósito", key="p6_cambiar"):
        st.session_state.ir_a_paso = 4
        st.rerun()


# ---------------------------------------------------------------------------
# Paso 7 · Metas de ser, de hacer y de acción
# ---------------------------------------------------------------------------
def _paso7(cuaderno: dict) -> None:
    perfil = cuaderno["perfil"]
    if "p7_metas" not in st.session_state:
        st.session_state.p7_metas = [dict(m) for m in perfil["metas_ser"]]
    metas = st.session_state.p7_metas

    with st.expander("Ejemplos del curso del autor"):
        st.markdown("**Metas de ser** (quién quieres ser)  \n" + " · ".join(contenido.SER_EJEMPLOS))
        st.markdown("**Metas de hacer** (cómo actúa esa persona)  \n" + " · ".join(contenido.HACER_EJEMPLOS))
        st.markdown("**Metas de acción** (lo que haces de forma concreta)  \n" + " · ".join(contenido.ACCION_EJEMPLOS))

    if not metas:
        st.info("Agrega tu primera meta de ser: ¿quién quieres ser?")

    for meta in metas:
        mid = meta["id"]
        with st.container(border=True):
            c1, c2 = st.columns([5, 1])
            c1.text_input("Meta de ser: ¿quién quieres ser?", value=meta.get("ser", ""), key=f"p7_ser_{mid}", placeholder="Ser un buen amigo")
            c2.markdown("<div style='height: 1.9rem'></div>", unsafe_allow_html=True)
            quitar = c2.button("Quitar", key=f"p7_quitar_{mid}")
            st.text_input(
                "Metas de hacer: ¿cómo actúa esa persona? (sepáralas con comas)",
                value=meta.get("hacer", ""),
                key=f"p7_hacer_{mid}",
                placeholder="escucha, calmado, generoso",
            )
            st.text_area(
                "Metas de acción: ¿qué haces de forma concreta? (una por renglón)",
                value="\n".join(meta.get("acciones", [])),
                key=f"p7_acciones_{mid}",
                height=110,
                placeholder="Leer 20 minutos\nCaminar 30 minutos",
            )
            if quitar:
                st.session_state.p7_metas = [m for m in metas if m["id"] != mid]
                st.rerun()

    if st.button("＋ Agregar meta de ser", key="p7_agregar"):
        metas.append({"id": uuid.uuid4().hex[:8], "ser": "", "hacer": "", "acciones": []})
        st.rerun()

    if st.button("Guardar paso 7", type="primary", key="p7_guardar", disabled=not metas):
        nuevas = []
        for meta in metas:
            mid = meta["id"]
            acciones = st.session_state[f"p7_acciones_{mid}"]
            nuevas.append(
                {
                    "id": mid,
                    "ser": st.session_state[f"p7_ser_{mid}"].strip(),
                    "hacer": st.session_state[f"p7_hacer_{mid}"].strip(),
                    "acciones": [a.strip() for a in acciones.splitlines() if a.strip()],
                }
            )
        st.session_state.p7_metas = [dict(m) for m in nuevas]
        perfil["metas_ser"] = [dict(m) for m in nuevas]
        guardar_y_avisa("Paso 7 guardado. Tus metas de acción ya aparecen como casillas en «Hoy».")


main()
