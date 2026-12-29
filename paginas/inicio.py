"""Inicio: tu propósito a la vista, el avance de los pasos y el estado del día."""

import datetime as dt

import streamlit as st

import almacen
import contenido
from ui import botones_exportar, caja_proposito, css, datos


def main() -> None:
    css()
    cuaderno = datos()
    perfil = cuaderno["perfil"]

    st.title(contenido.TITULO)
    st.caption(contenido.SUBTITULO)

    st.subheader("Mi propósito")
    if perfil["proposito"].strip():
        if perfil["proposito_trabajo"].strip():
            vida, trabajo = st.tabs(["En la vida", "En el trabajo"])
            with vida:
                caja_proposito(perfil["proposito"])
            with trabajo:
                caja_proposito(perfil["proposito_trabajo"])
        else:
            caja_proposito(perfil["proposito"])
    else:
        st.info("Todavía no has escrito tu propósito. Los pasos te llevan de tus valores a una sola declaración.")
        if st.button("Empezar por el paso 1", type="primary", key="inicio_empezar"):
            st.switch_page("paginas/pasos.py")

    st.subheader("Tus pasos")
    hechos = almacen.completado_pasos(cuaderno)
    completados = sum(hechos.values())
    st.progress(completados / len(contenido.PASOS), text=f"{completados} de {len(contenido.PASOS)} pasos con contenido")
    for paso in contenido.PASOS:
        marca = "✅" if hechos[paso["numero"]] else "⬜"
        st.markdown(f"{marca} **{paso['corto']}** · {paso['titulo']}")
    if completados < len(contenido.PASOS):
        if st.button("Seguir con los pasos", key="inicio_pasos"):
            st.switch_page("paginas/pasos.py")

    st.subheader("Tu día")
    registro = cuaderno["registros"].get(dt.date.today().isoformat())
    c1, c2, c3 = st.columns(3)
    c1.metric("Energía hoy", f"{registro['energia']} / 7" if registro and registro.get("energia") else "—", help="1 = agotado, 7 = «en llamas»")
    c2.metric("Viví mi propósito", f"{registro['alineacion']} / 7" if registro and registro.get("alineacion") else "—")
    c3.metric("Días registrados", len(cuaderno["registros"]), delta=f"Racha de {almacen.en_dias(almacen.racha(cuaderno))}" if almacen.racha(cuaderno) else None)
    if not registro:
        st.caption("Todavía no registras tu día. Son un par de minutos.")
        if st.button("Registrar hoy", key="inicio_hoy"):
            st.switch_page("paginas/hoy.py")
    else:
        if st.button("Ver mi progreso", key="inicio_progreso"):
            st.switch_page("paginas/progreso.py")

    st.divider()
    frase = contenido.FRASES[dt.date.today().timetuple().tm_yday % len(contenido.FRASES)]
    st.markdown(f"> «{frase[0]}»  \n> — {frase[1]}")

    st.divider()
    st.markdown("#### Llévalo contigo")
    st.caption("«Publica tu propósito en un lugar que veas todos los días.» El cuadernillo en Word sirve para imprimirlo y pegarlo donde lo veas.")
    botones_exportar(cuaderno)


main()
