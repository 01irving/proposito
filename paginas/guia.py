"""Guía: lo esencial del libro para consultarlo, con ejercicios guiados."""

import time

import streamlit as st

import almacen
import contenido
from ui import css, datos

RESPIRACIONES = {
    "Respiración 4-7-8 (para dormir o calmarte)": [("Inhala por la nariz", 4), ("Sostén", 7), ("Exhala por la boca", 8)],
    "Medio minuto de respiración atenta (7 y 7)": [("Inhala", 7), ("Exhala", 7)],
    "Diez respiraciones lentas": [("Inhala despacio", 5), ("Exhala despacio", 5)],
}


def main() -> None:
    css()
    cuaderno = datos()

    st.title("Guía del libro")
    st.caption("Lo esencial de «Life on Purpose» para consultarlo cuando lo necesites. Son traducciones libres y resumidas; el libro dice todo esto mucho mejor.")

    t1, t2, t3, t4, t5 = st.tabs(["El marco", "SPACE", "Meditaciones", "Ejercicios", "Tormentas y frases"])
    with t1:
        _marco()
    with t2:
        _space()
    with t3:
        _meditaciones()
    with t4:
        _ejercicios(cuaderno)
    with t5:
        _tormentas()
        _frases()


def _marco() -> None:
    st.markdown("### El puerto, el viento y el timón")
    st.markdown(contenido.MARCO)
    st.markdown(
        '<div class="bloque-dibujo">⛵ Propósito &nbsp;⇄&nbsp; 💨 Energía y fuerza de voluntad &nbsp;⇄&nbsp; 🌊 SPACE</div>',
        unsafe_allow_html=True,
    )
    st.markdown("### Lo que sabemos")
    st.markdown("\n".join(f"{i}. {punto}" for i, punto in enumerate(contenido.LO_QUE_SABEMOS, 1)))

    st.markdown("### Los pasos")
    for paso in contenido.PASOS:
        st.markdown(f"**{paso['corto']} · {paso['titulo']}**  \n{paso['nota']}")

    st.markdown("### Tres ideas clave")
    st.markdown(
        "**Sentido y propósito no son lo mismo.** El sentido pregunta «¿por qué estoy aquí?»; el propósito se ocupa de lo que "
        "más valoramos, y vivir con propósito, de si estamos viviendo para lo que más importa.\n\n"
        "**Hay dos clases de felicidad.** La hedonía es el placer de cumplir deseos de corto plazo. La eudaimonía es la "
        "felicidad de vivir conforme a tu mejor yo. En los estudios del libro, el bienestar eudaimónico se asoció con que el "
        "cuerpo exprimiera genes antivirales, y el hedónico, con genes de inflamación.\n\n"
        "**La fuerza de voluntad es un músculo.** Se gasta cuando el ego se siente amenazado, con el esfuerzo mental y con "
        "el exceso de trabajo. Se recarga con sueño, presencia, actividad, creatividad y comida. Y afirmar tus valores "
        "trascendentes antes de un día difícil la recarga: en un experimento, quienes escribieron sobre esos valores "
        "comieron 3 galletas; sobre valores de imagen, 5; sobre su rutina diaria, 8."
    )


def _space() -> None:
    st.markdown(contenido.MARCO)
    st.caption(contenido.SPACE_NOTA)
    letras = contenido.LETRAS_SPACE
    pestañas = st.tabs([f"{letra} · {contenido.SPACE[letra]['nombre']}" for letra in letras])
    for pestaña, letra in zip(pestañas, letras):
        with pestaña:
            datos_letra = contenido.SPACE[letra]
            st.markdown(f"**{datos_letra['ingles']}** · {datos_letra['resumen'].lower()}")
            st.markdown(datos_letra["por_que"][0])
            st.markdown("**Lo más importante**")
            st.markdown("\n".join(f"- {n}" for n in datos_letra["numeros"]))
            total = sum(len(tips) for _, tips in datos_letra["consejos"])
            st.markdown(f"**Consejos sencillos ({total})**")
            numero = 0
            for grupo, tips in datos_letra["consejos"]:
                if grupo:
                    st.markdown(f"*{grupo}*")
                st.markdown("\n".join(f"{numero + i}. {tip}" for i, tip in enumerate(tips, 1)))
                numero += len(tips)
            st.caption(f"{datos_letra['capitulo']} de «Life on Purpose».")


def _meditaciones() -> None:
    eleccion = st.radio("Meditación guiada", ["Respiración o mantra", "Bondad amorosa"], horizontal=True, key="g_meditacion")
    pasos = contenido.MED_RESPIRACION if eleccion == "Respiración o mantra" else contenido.MED_BONDAD
    st.markdown("\n".join(f"{i}. {paso}" for i, paso in enumerate(pasos, 1)))
    st.caption("Cap. 9 de «Life on Purpose».")

    st.divider()
    st.markdown("### Practicar ahora")
    ejercicio = st.selectbox("Ejercicio de respiración", list(RESPIRACIONES), key="g_respiracion")
    repeticiones = st.slider("Repeticiones", 1, 10, value=4, key="g_repeticiones")
    if st.button("Empezar", type="primary", key="g_empezar"):
        lugar = st.empty()
        for fase, segundos in RESPIRACIONES[ejercicio] * repeticiones:
            for restante in range(segundos, 0, -1):
                lugar.markdown(f"<div class='bloque-dibujo'>{fase} · {restante}</div>", unsafe_allow_html=True)
                time.sleep(1)
        lugar.markdown("<div class='bloque-dibujo'>✓ Terminaste</div>", unsafe_allow_html=True)


def _ejercicios(cuaderno: dict) -> None:
    perfil = cuaderno["perfil"]
    ejercicios = contenido.EJERCICIOS
    ladrillo = ejercicios["ladrillo"]
    with st.expander(f"🧱 {ladrillo['titulo']}", expanded=True):
        st.markdown(ladrillo["texto"])
        st.caption(ladrillo["fuente"])
        usos = st.text_area("Tus usos para un ladrillo (uno por renglón)", key="g_ladrillo", height=140)
        st.metric("Usos que se te ocurrieron", len([u for u in usos.splitlines() if u.strip()]), delta=ladrillo["referencia"], delta_color="off")
        for i, pregunta in enumerate(ladrillo["preguntas"]):
            st.radio(pregunta, ["Sí", "Más o menos", "No"], index=None, horizontal=True, key=f"g_ladrillo_{i}")

    que_haria = ejercicios["que_haria"]
    with st.expander(f"🧭 {que_haria['titulo']}"):
        st.markdown(que_haria["texto"])
        st.caption(que_haria["fuente"])
        nombres = [p.get("nombre", "").strip() for p in perfil["personas"] if p.get("nombre", "").strip()]
        quien = st.selectbox("Elige a alguien de tu paso 2", nombres, key="g_quien") if nombres else st.text_input("¿A quién admiras?", key="g_quien_libre").strip()
        if quien:
            st.markdown(f"### ¿Qué haría {quien}?")
            st.text_area("Tu respuesta", key="g_que_haria", height=100)

    lapida = ejercicios["lapida_rapida"]
    with st.expander(f"🪦 {lapida['titulo']}"):
        st.markdown(lapida["texto"])
        st.caption(lapida["fuente"])
        obsesion = st.text_input("¿Qué te está obsesionando ahora mismo?", key="g_obsesion")
        if st.button("Preguntarle a mi lápida", key="g_lapida_boton"):
            st.session_state.g_respuesta_lapida = obsesion.strip()
        if st.session_state.get("g_respuesta_lapida"):
            st.markdown(f"> ¿Quieres que **«{st.session_state.g_respuesta_lapida}»** aparezca en tu lápida?")
            st.markdown("\n".join(f"- {p}" for p in lapida["preguntas"]))

    sin_otra = ejercicios["sin_otra_vida"]
    with st.expander(f"🌅 {sin_otra['titulo']}"):
        st.markdown(sin_otra["texto"])
        st.caption(sin_otra["fuente"])
        st.radio("¿Vivirías tu vida de manera distinta?", ["Sí", "No", "No estoy seguro"], index=None, horizontal=True, key="g_sin_otra")
        st.text_area("¿Qué cambiarías esta semana?", key="g_sin_otra_cambio")

    distraido = ejercicios["distraido"]
    with st.expander(f"🌊 {distraido['titulo']}"):
        st.markdown(distraido["texto"])
        st.caption(distraido["fuente"])
        st.radio("¿Te distraen las cosas de afuera?", ["Sí, mucho", "A veces", "Poco"], index=None, horizontal=True, key="g_distraido")
        st.text_area("¿Qué te impide mirar hacia adentro?", key="g_distraido_pregunta")

    trascendente = ejercicios["trascendente"]
    with st.expander(f"🪞 {trascendente['titulo']}"):
        st.markdown(trascendente["texto"])
        st.caption(trascendente["fuente"])
        st.radio(
            "¿De qué hablas normalmente?",
            ["De mí: mis problemas y mis quejas", "Un poco de ambos", "De otros y de lo que importa"],
            index=None,
            horizontal=True,
            key="g_trascendente",
        )

    tiempo = ejercicios["tiempo_rol"]
    with st.expander(f"⏱️ {tiempo['titulo']}"):
        st.markdown(tiempo["texto"])
        st.caption(tiempo["fuente"])
        columnas = st.columns(4)
        for columna, (rol, etiqueta) in zip(columnas, contenido.ROLES.items()):
            columna.slider(etiqueta, 0, 100, value=25, key=f"g_tiempo_{rol}", format="%d %%")
        st.caption("Una foto aproximada de tu semana; no tiene que sumar 100 %.")
        st.text_area(tiempo["pregunta_final"], key="g_tiempo_pregunta")

    valor = ejercicios["valor_mas_importante"]
    with st.expander(f"💛 {valor['titulo']}"):
        st.markdown(valor["texto"])
        st.caption(valor["fuente"])
        valores = almacen.valores_de(cuaderno)
        if valores:
            st.selectbox("Tu valor más importante", valores, key="g_valor")
        else:
            st.text_input("Tu valor más importante", key="g_valor_libre")
        st.text_area("¿Por qué es significativo para ti?", key="g_valor_porque", height=120)
        st.multiselect("¿Cómo te hizo sentir escribirlo?", ["Amor", "Conexión", "Empatía", "Otra cosa"], key="g_valor_sentir")
        st.caption(valor["referencia"])


def _tormentas() -> None:
    st.markdown(contenido.TORMENTAS["que_son"])
    st.markdown("### Cómo navegar una tormenta")
    st.markdown("\n".join(f"{i}. {paso}" for i, paso in enumerate(contenido.TORMENTAS["pasos"], 1)))
    st.markdown(contenido.TORMENTAS["proposito_elastico"])
    if st.button("Registrar la tormenta de hoy", key="g_tormenta_boton"):
        st.switch_page("paginas/hoy.py")


def _frases() -> None:
    st.markdown("### Frases del libro")
    for texto, fuente in contenido.FRASES:
        st.markdown(f"> «{texto}»  \n> — {fuente}")


main()
