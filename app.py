"""Mi Propósito: cuaderno interactivo basado en «Life on Purpose», de Victor J. Strecher.

Para abrir la app, desde esta carpeta:
    streamlit run app.py
o haz doble clic en iniciar.bat.
"""

import sys
from pathlib import Path

import streamlit as st

RAIZ = Path(__file__).resolve().parent
if str(RAIZ) not in sys.path:
    sys.path.insert(0, str(RAIZ))

import almacen  # noqa: E402
import contenido  # noqa: E402

st.set_page_config(page_title=contenido.TITULO, page_icon="🧭", layout="centered")

if "datos" not in st.session_state:
    try:
        st.session_state.datos = almacen.cargar()
    except almacen.ErrorDeLectura as error:
        st.error(str(error), icon="⚠️")
        st.stop()

# En Streamlit 1.45 (el instalado) st.navigation devuelve la página elegida y
# hay que ejecutarla con .run(). En versiones nuevas la ejecuta sola y devuelve None.
pagina = st.navigation(
    {
        "Cuaderno": [
            st.Page("paginas/inicio.py", title="Inicio", icon="🏠", url_path="inicio", default=True),
            st.Page("paginas/pasos.py", title="Pasos", icon="📝", url_path="pasos"),
        ],
        "Día a día": [
            st.Page("paginas/hoy.py", title="Hoy", icon="☀️", url_path="hoy"),
            st.Page("paginas/progreso.py", title="Progreso", icon="📈", url_path="progreso"),
        ],
        "Consultar": [
            st.Page("paginas/guia.py", title="Guía del libro", icon="📚", url_path="guia"),
        ],
    }
)
if pagina is not None:
    pagina.run()
