"""Progreso: gráficas de energía, SPACE y propósito a lo largo de los días."""

from io import BytesIO

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

import almacen
from ui import css, datos

NOMBRES = {
    "Energia": "Energía (1-7)",
    "Alineacion": "Viví mi propósito (1-7)",
    "Sueno": "S · Sueño",
    "Presencia": "P · Presencia",
    "Actividad": "A · Actividad",
    "Creatividad": "C · Creatividad",
    "Alimentacion": "E · Alimentación",
}
DIAS_EN_TABLA = 30


def main() -> None:
    css()
    cuaderno = datos()

    st.title("Progreso")
    if not cuaderno["registros"]:
        st.info("Aún no hay días registrados. Registra tu primer día en «Hoy».")
        if st.button("Ir a Hoy", type="primary", key="progreso_hoy"):
            st.switch_page("paginas/hoy.py")
        return
    st.caption("Cada punto es un día registrado. Pasa el cursor por la gráfica para ver los valores.")

    tabla = almacen.tabla_registros(cuaderno)
    racha = almacen.racha(cuaderno)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Días registrados", len(tabla))
    c2.metric("Racha", almacen.en_dias(racha), help="Días seguidos registrados hasta hoy (o hasta ayer si hoy aún no).")
    c3.metric("Energía promedio", _promedio(tabla["Energia"]), help="Escala de 1 a 7.")
    c4.metric("Propósito promedio", _promedio(tabla["Alineacion"]), help="«¿Viví mi propósito hoy?», de 1 a 7.")

    st.subheader("Energía y propósito")
    st.plotly_chart(_lineas(tabla, ["Energia", "Alineacion"], (1, 7)), use_container_width=True, key="grafica_energia")

    st.subheader("SPACE")
    st.plotly_chart(_lineas(tabla, ["Sueno", "Presencia", "Actividad", "Creatividad", "Alimentacion"], (1, 5)), use_container_width=True, key="grafica_space")

    _observaciones(tabla)

    st.subheader("Tabla de días")
    st.caption("La tabla muestra lo principal, del más reciente al más viejo; las descargas traen todas las columnas.")
    # La tabla se dibuja como texto: los widgets de tabla de Streamlit necesitan
    # pyarrow, que no carga en algunos equipos (como este).
    vista = _vista(tabla).iloc[::-1]
    st.markdown(_tabla_markdown(vista.iloc[:DIAS_EN_TABLA]))
    if len(vista) > DIAS_EN_TABLA:
        anteriores = vista.iloc[DIAS_EN_TABLA:]
        with st.expander(f"Ver los {len(anteriores)} días anteriores"):
            st.markdown(_tabla_markdown(anteriores))

    c1, c2 = st.columns(2)
    c1.download_button(
        "Descargar en Excel",
        data=_excel(tabla),
        file_name="Mi proposito - registro.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key="progreso_excel",
        use_container_width=True,
    )
    c2.download_button(
        "Descargar en CSV",
        data=tabla.to_csv().encode("utf-8-sig"),
        file_name="Mi proposito - registro.csv",
        mime="text/csv",
        key="progreso_csv",
        use_container_width=True,
    )


def _promedio(serie: pd.Series) -> str:
    validos = serie.dropna()
    return f"{validos.mean():.1f}" if len(validos) else "—"


ENCABEZADOS = {
    "Fecha": "Fecha",
    "Energia": "Energía",
    "Alineacion": "Propósito",
    "Sueno": "S",
    "Presencia": "P",
    "Actividad": "A",
    "Creatividad": "C",
    "Alimentacion": "E",
    "SPACE": "SPACE",
    "Acciones": "Acciones",
    "Tormenta": "Tormenta",
    "Nota": "Nota",
}


def _vista(tabla: pd.DataFrame) -> pd.DataFrame:
    """La tabla como se muestra: columnas principales, nombres claros y casillas vacías en vez de NaN."""
    vista = tabla.reset_index()[list(ENCABEZADOS)].rename(columns=ENCABEZADOS)
    vista["Fecha"] = pd.to_datetime(vista["Fecha"]).dt.strftime("%d/%m/%Y")
    vista["Tormenta"] = ["⛈️" if t else "" for t in vista["Tormenta"]]
    vista["Acciones"] = vista["Acciones"].map(lambda n: "" if pd.isna(n) else int(n))
    return vista.astype(object).where(vista.notna(), "")


def _tabla_markdown(vista: pd.DataFrame) -> str:
    """Una tabla Markdown con las filas dadas (sin índice)."""
    encabezado = "| " + " | ".join(vista.columns) + " |"
    separador = "|" + "|".join("---" for _ in vista.columns) + "|"
    filas = [
        "| " + " | ".join(str(valor).replace("|", "\\|").replace("\n", " ") for valor in fila) + " |"
        for fila in vista.itertuples(index=False)
    ]
    return "\n".join([encabezado, separador, *filas])


def _lineas(tabla: pd.DataFrame, columnas: list[str], rango: tuple[int, int]) -> go.Figure:
    # Eje por categorías (un punto por día registrado): con fechas continuas,
    # cuando hay pocos días las marcas caen dentro del mismo día y se repiten.
    fechas = [pd.to_datetime(dia).strftime("%d/%m") for dia in tabla.index]
    figura = go.Figure()
    for columna in columnas:
        figura.add_trace(go.Scatter(x=fechas, y=tabla[columna], mode="lines+markers", name=NOMBRES[columna], connectgaps=False))
    figura.update_layout(
        height=320,
        margin=dict(l=10, r=10, t=10, b=10),
        yaxis=dict(range=rango, dtick=1),
        xaxis=dict(type="category"),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0),
        hovermode="x unified",
    )
    return figura


def _observaciones(tabla: pd.DataFrame) -> None:
    """Lo que muestran los días registrados, sin adornos."""
    notas = []
    space = [c for c in ("Sueno", "Presencia", "Actividad", "Creatividad", "Alimentacion") if tabla[c].notna().any()]
    if space:
        promedios = tabla[space].mean()
        bajo, alto = promedios.idxmin(), promedios.idxmax()
        if promedios[bajo] < promedios[alto]:
            notas.append(
                f"Tu hábito más fuerte es **{NOMBRES[alto]}** ({promedios[alto]:.1f} de 5) y el más flojo es "
                f"**{NOMBRES[bajo]}** ({promedios[bajo]:.1f} de 5)."
            )
    con_alta, con_baja = tabla[tabla["SPACE"] >= 3]["Energia"].dropna(), tabla[tabla["SPACE"] < 3]["Energia"].dropna()
    if len(con_alta) >= 2 and len(con_baja) >= 2:
        notas.append(
            f"Cuando tu SPACE promedio es de 3 o más, tu energía promedio es **{con_alta.mean():.1f}**; cuando baja de 3, es "
            f"**{con_baja.mean():.1f}**."
        )
    tormentas = tabla[tabla["Tormenta"]]
    sin_tormentas = tabla[~tabla["Tormenta"]]
    if len(tormentas) >= 2 and len(sin_tormentas) >= 2:
        notas.append(
            f"En días con tormenta, «viví mi propósito» promedia **{tormentas['Alineacion'].mean():.1f}**; en días sin tormenta, "
            f"**{sin_tormentas['Alineacion'].mean():.1f}**."
        )
    acciones = tabla["Acciones"]
    if (acciones > 0).any():
        notas.append(f"Has completado **{int(acciones.sum())}** acciones de tu paso 7 en {int((acciones > 0).sum())} días.")
    if notas:
        st.markdown("**Lo que muestran tus días**")
        for nota in notas:
            st.markdown(f"- {nota}")


def _excel(tabla: pd.DataFrame) -> bytes:
    buffer = BytesIO()
    tabla.to_excel(buffer)
    return buffer.getvalue()


main()
