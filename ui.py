"""Piezas de interfaz que comparten todas las páginas."""

import html

import streamlit as st

import almacen
import contenido
import exportar

ESTILO = """
<style>
.caja-proposito {
    background: linear-gradient(135deg, #e3f2ef 0%, #f3f8fa 100%);
    border-left: 6px solid #1f7a8c;
    border-radius: 12px;
    padding: 1.1rem 1.3rem;
    font-size: 1.25rem;
    line-height: 1.5;
    color: #14323a;
    margin-bottom: 0.6rem;
}
.lapida {
    background: linear-gradient(160deg, #8a94a0 0%, #5d6672 60%, #4b535d 100%);
    color: #f4f5f7;
    border-radius: 110px 110px 10px 10px;
    padding: 2.2rem 1.6rem 1.8rem;
    max-width: 430px;
    margin: 1rem auto 0.4rem;
    text-align: center;
    font-family: Georgia, "Times New Roman", serif;
    box-shadow: 0 10px 24px rgba(0, 0, 0, 0.22);
}
.lapida .nombre { font-size: 1.35rem; letter-spacing: 0.06em; margin-bottom: 0.3rem; }
.lapida .fechas { font-size: 0.95rem; opacity: 0.85; margin-bottom: 0.8rem; }
.lapida .epitafio { font-size: 1.05rem; font-style: italic; line-height: 1.45; white-space: pre-wrap; }
.lapida .epitafio.vacia { opacity: 0.5; }
.bloque-dibujo {
    text-align: center;
    font-size: 1.5rem;
    line-height: 2.2;
    padding: 0.6rem 0;
}
</style>
"""


def datos() -> dict:
    """El cuaderno de esta sesión."""
    return st.session_state.datos


def css():
    st.markdown(ESTILO, unsafe_allow_html=True)


def guardar_y_avisa(mensaje: str) -> None:
    almacen.guardar(st.session_state.datos)
    st.success(mensaje)


def caja_proposito(texto: str) -> None:
    """Muestra el propósito en un recuadro destacado."""
    if texto.strip():
        st.markdown(
            f'<div class="caja-proposito">{html.escape(texto.strip()).replace(chr(10), "<br>")}</div>',
            unsafe_allow_html=True,
        )


def lapida(nombre: str, nacimiento: str, epitafio: str) -> None:
    """Dibujo de la lápida del paso 3."""
    vacia = not epitafio.strip()
    st.markdown(
        '<div class="lapida">'
        f'<div class="nombre">{html.escape(nombre.strip() or "Tu nombre")}</div>'
        f'<div class="fechas">{html.escape(nacimiento)} &nbsp;—&nbsp; HOY</div>'
        f'<div class="epitafio{" vacia" if vacia else ""}">{html.escape(epitafio.strip() or "Aquí va tu epitafio")}</div>'
        "</div>",
        unsafe_allow_html=True,
    )


def botones_exportar(datos_actual: dict) -> None:
    """Descarga del cuadernillo en Word, con respuestas o en blanco."""
    c1, c2 = st.columns(2)
    c1.download_button(
        "Cuadernillo con mis respuestas",
        data=exportar.generar_docx(datos_actual, lleno=True),
        file_name="Mi proposito - cuadernillo.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        key="descargar_lleno",
        use_container_width=True,
        help="Documento de Word con los pasos y lo que ya contestaste.",
    )
    c2.download_button(
        "Formato en blanco para imprimir",
        data=exportar.generar_docx(lleno=False),
        file_name="Mi proposito - formato en blanco.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        key="descargar_blanco",
        use_container_width=True,
        help="El mismo cuadernillo con renglones vacíos, para llenarlo a mano.",
    )


def lista_citas(citas, clase="") -> None:
    """Varias citas o ejemplos como lista con la fuente entre paréntesis."""
    for quien, texto in citas:
        st.markdown(f"**{quien}**  \n«{texto}»")
