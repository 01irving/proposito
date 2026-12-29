"""Hoy: el registro diario de energía, SPACE, propósito y tormentas."""

import datetime as dt

import streamlit as st

import almacen
import contenido
from ui import css, datos, guardar_y_avisa


def main() -> None:
    css()
    cuaderno = datos()
    perfil = cuaderno["perfil"]

    st.title("Hoy")
    st.caption("Un par de minutos al día: energía, los cinco hábitos SPACE y si viviste tu propósito.")

    hoy = dt.date.today()
    dia = st.date_input("Día", value=hoy, max_value=hoy, format="DD/MM/YYYY", key="h_dia")
    clave = dia.isoformat()
    guardado = cuaderno["registros"].get(clave) or {}
    if guardado:
        st.caption("Este día ya está registrado. Puedes corregirlo y volver a guardarlo.")
    ayer = cuaderno["registros"].get((dia - dt.timedelta(days=1)).isoformat())
    if ayer and ayer.get("energia"):
        st.caption(f"Ayer: energía {ayer['energia']} de 7" + (f", propósito {ayer['alineacion']} de 7." if ayer.get("alineacion") else "."))

    if perfil["proposito"].strip():
        with st.expander("Mi propósito (para tenerlo presente)"):
            st.markdown(f"**{perfil['proposito']}**")

    st.subheader("Energía")
    st.caption(contenido.EJERCICIOS["energia"]["texto"])
    energia = st.slider(
        "Tu energía en las últimas 24 horas",
        1, 7,
        value=guardado.get("energia") or 4,
        format="%d",
        key=f"h_energia_{clave}",
        help="1 = agotado · 7 = «en llamas»",
    )
    c1, c2, c3 = st.columns(3)
    entusiasmado = c1.checkbox("Entusiasmado y concentrado", value=guardado.get("entusiasmado", False), key=f"h_entusiasta_{clave}")
    duro = c2.checkbox("Me duró todo el día", value=guardado.get("duro_todo_el_dia", False), key=f"h_duro_{clave}")
    correcta = c3.checkbox("Fue la energía correcta", value=guardado.get("energia_correcta", False), key=f"h_correcta_{clave}", help="Dirigida a tu propósito, no regada entre varias cosas a la vez.")

    st.subheader("SPACE")
    st.caption(contenido.SPACE_NOTA + " Califica de 1 (nada) a 5 (muy bien) cada hábito de hoy.")
    s1, s2, s3 = st.columns(3)
    sueno = s1.slider("S · Sueño", 1, 5, value=guardado.get("sueno") or 3, key=f"h_sueno_{clave}", help=contenido.SPACE["S"]["por_que"][0])
    presencia = s2.slider("P · Presencia", 1, 5, value=guardado.get("presencia") or 3, key=f"h_presencia_{clave}", help=contenido.SPACE["P"]["por_que"][0])
    actividad = s3.slider("A · Actividad", 1, 5, value=guardado.get("actividad") or 3, key=f"h_actividad_{clave}", help=contenido.SPACE["A"]["por_que"][0])
    s4, s5 = st.columns(2)
    creatividad = s4.slider("C · Creatividad", 1, 5, value=guardado.get("creatividad") or 3, key=f"h_creatividad_{clave}", help=contenido.SPACE["C"]["por_que"][0])
    alimentacion = s5.slider("E · Alimentación", 1, 5, value=guardado.get("alimentacion") or 3, key=f"h_alimentacion_{clave}", help=contenido.SPACE["E"]["por_que"][0])
    with st.expander("Detalles (opcional)"):
        d1, d2, d3 = st.columns(3)
        horas = d1.number_input("Horas de sueño", 0.0, 16.0, value=guardado.get("horas_sueno") or 0.0, step=0.5, key=f"h_horas_{clave}", help="La mayoría necesitamos al menos 7.")
        minutos_actividad = d2.number_input("Minutos de actividad", 0, 600, value=guardado.get("minutos_actividad") or 0, step=5, key=f"h_min_act_{clave}")
        minutos_presencia = d3.number_input("Minutos de presencia", 0, 300, value=guardado.get("minutos_presencia") or 0, step=5, key=f"h_min_pre_{clave}")

    st.subheader("Mi propósito")
    alineacion = st.slider("¿Viví mi propósito hoy?", 1, 7, value=guardado.get("alineacion") or 4, format="%d", key=f"h_alineacion_{clave}", help="1 = nada · 7 = plenamente")

    acciones = almacen.acciones_concretas(cuaderno)
    if acciones:
        hechas = st.multiselect("Acciones que hice hoy", acciones, default=[a for a in guardado.get("acciones_hechas", []) if a in acciones], key=f"h_acciones_{clave}")
    else:
        st.caption("Define tus metas de acción en el paso 7 para marcarlas aquí cada día.")
        hechas = []

    valores = almacen.valores_de(cuaderno)
    if valores:
        vividos = st.multiselect("Valores con los que viví alineado hoy", valores, default=[v for v in guardado.get("valores_vividos", []) if v in valores], key=f"h_valores_{clave}")
    else:
        vividos = []

    with st.expander("Revisión nocturna"):
        st.caption("«Quiero despertar con mi propósito en primer lugar en la mente y acostarme sabiendo que trabajé por él.»")
        avanzados = []
        for rol in almacen.roles_con_meta(cuaderno):
            if st.checkbox(f"Avancé en mi meta de {contenido.ROLES[rol].lower()}", value=rol in guardado.get("roles_avanzados", []), key=f"h_rol_{rol}_{clave}"):
                avanzados.append(rol)
        revision = st.text_area(
            "¿Qué hice hoy por mi propósito? Si no hice nada, tengo que explicármelo a mí mismo.",
            value=guardado.get("revision", ""),
            key=f"h_revision_{clave}",
        )

    tormenta = _tormenta(clave, guardado.get("tormenta"))
    nota = st.text_area("Nota del día", value=guardado.get("nota", ""), key=f"h_nota_{clave}")

    if st.button("Guardar día", type="primary", key=f"h_guardar_{clave}"):
        registro = {
            "energia": energia,
            "entusiasmado": entusiasmado,
            "duro_todo_el_dia": duro,
            "energia_correcta": correcta,
            "sueno": sueno,
            "presencia": presencia,
            "actividad": actividad,
            "creatividad": creatividad,
            "alimentacion": alimentacion,
            "horas_sueno": horas or None,
            "minutos_actividad": minutos_actividad or None,
            "minutos_presencia": minutos_presencia or None,
            "alineacion": alineacion,
            "acciones_hechas": hechas,
            "valores_vividos": vividos,
            "roles_avanzados": avanzados,
            "revision": revision.strip(),
            "tormenta": tormenta,
            "nota": nota.strip(),
        }
        almacen.guardar_registro(cuaderno, dia, registro)
        guardar_y_avisa(f"Día {dia.strftime('%d/%m/%Y')} guardado.")
        if st.session_state.get("h_primero_" + clave) is None:
            st.session_state["h_primero_" + clave] = True
            st.snow()


def _tormenta(clave: str, anterior: dict | None) -> dict | None:
    """Sección opcional para los días con tormenta."""
    with st.expander("⛈️ Tormenta del día"):
        st.caption(contenido.TORMENTAS["que_son"])
        hubo = st.toggle("Hoy hubo una tormenta", value=bool(anterior), key=f"h_tormenta_{clave}")
        if not hubo:
            return None
        anterior = anterior or {}
        que = st.text_area("¿Qué pasó?", value=anterior.get("que", ""), key=f"h_torque_{clave}")
        como = st.radio(
            "Lo viví como",
            ["Amenaza", "Reto"],
            index=["Amenaza", "Reto"].index(anterior["como"]) if anterior.get("como") in ("Amenaza", "Reto") else None,
            horizontal=True,
            key=f"h_torcomo_{clave}",
            help="Quienes ven la adversidad como un reto crecen más.",
        )
        cambiar = st.text_area("Cambiar: ¿cómo puedo verlo de otra manera, como un reto o una lección?", value=anterior.get("cambiar", ""), key=f"h_torcambiar_{clave}")
        persistir = st.text_area("Persistir: ¿hacia qué meta sigo avanzando?", value=anterior.get("persistir", ""), key=f"h_torpersistir_{clave}")
        return {"que": que.strip(), "como": como, "cambiar": cambiar.strip(), "persistir": persistir.strip()}


main()
