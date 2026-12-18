import streamlit as st


def render():
    st.header("15. `streamlit`: Controles de Interfaz y Estado de Entrega")
    st.caption("Panel de control interactivo para verificar el estado de los 15 módulos del arsenal.")

    modulos_listos = st.multiselect(
        "Marca los módulos que ya probaste sin error:",
        [f"Módulo {i:02d}" for i in range(1, 16)],
        default=[f"Módulo {i:02d}" for i in range(1, 11)],
    )

    progreso = len(modulos_listos) / 15.0
    st.progress(progreso)
    st.metric("Avance verificado", f"{len(modulos_listos)} / 15 ({progreso*100:.0f}%)")

    tema = st.radio("Estilo de presentación para exposición:", ["Técnico / sobrio", "Académico / didáctico"], horizontal=True)
    if st.button("Generar nota de verificación"):
        st.success(f"Checklist listo en modo '{tema}' con {len(modulos_listos)} módulos confirmados.")

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Gestiona widgets reactivos, estado de sesión y re-renderizado declarativo en el navegador.")
        st.code(
            "import streamlit as st\n"
            "st.progress(len(modulos_listos) / 15.0)\n"
            "st.multiselect('...', opciones)",
            language="python",
        )
