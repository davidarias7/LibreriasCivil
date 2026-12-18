import streamlit as st

try:
    from anastruct import SystemElements
    ANASTRUCT_OK = True
except Exception:
    ANASTRUCT_OK = False


def render():
    st.header("13. `anastruct`: Análisis Estructural (Viga / Pórtico 2D)")
    st.caption("Resuelve reacciones y diagramas de una viga biapoyada con carga puntual central.")

    if not ANASTRUCT_OK:
        st.warning(
            "`anastruct` no está disponible en este entorno. Instálalo con `pip install anastruct` "
            "o revisa compatibilidad con tu versión de Python/NumPy."
        )
        return

    c1, c2 = st.columns(2)
    luz = c1.number_input("Luz total L (m):", min_value=2.0, value=8.0, step=1.0)
    carga = c2.number_input("Carga puntual central P (kN):", min_value=1.0, value=50.0, step=5.0)

    ss = SystemElements()
    ss.add_element(location=[[0, 0], [luz / 2, 0]])
    ss.add_element(location=[[luz / 2, 0], [luz, 0]])
    ss.add_support_hinged(node_id=1)
    ss.add_support_roll(node_id=3)
    ss.point_load(node_id=2, Fy=-carga)
    ss.solve()

    r1 = ss.get_node_results_system(node_id=1)["Fy"]
    r3 = ss.get_node_results_system(node_id=3)["Fy"]

    m1, m2, m3 = st.columns(3)
    m1.metric("Reacción Nodo 1 (Fy)", f"{r1:.2f} kN")
    m2.metric("Reacción Nodo 3 (Fy)", f"{r3:.2f} kN")
    m3.metric("Momento Máximo (PL/4)", f"{carga * luz / 4:.2f} kN·m")

    fig = ss.show_bending_moment(show=False)
    st.pyplot(fig)

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Ensambla elementos finitos 2D por rigidez directa y calcula reacciones, cortantes y momentos.")
        st.code(
            "from anastruct import SystemElements\n"
            "ss = SystemElements()\n"
            "ss.add_element(location=[[0, 0], [L/2, 0]])\n"
            "ss.solve()",
            language="python",
        )
