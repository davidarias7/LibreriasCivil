import numpy as np
from scipy.integrate import trapezoid
import streamlit as st


def render():
    st.header("6. `scipy`: Área de Lote Irregular")
    st.caption("Calcula el área de un polígono por coordenadas (Shoelace) y verifica con `scipy.integrate.trapezoid`.")

    xs_txt = st.text_input("Coordenadas X (separadas por coma):", "0, 25, 32, 14, 0")
    ys_txt = st.text_input("Coordenadas Y (separadas por coma):", "0, 2, 18, 24, 0")

    try:
        x = np.array([float(v.strip()) for v in xs_txt.split(",") if v.strip()])
        y = np.array([float(v.strip()) for v in ys_txt.split(",") if v.strip()])
    except ValueError:
        st.error("Ingresa solo números separados por coma.")
        return

    if len(x) != len(y) or len(x) < 3:
        st.warning("Necesitas al menos 3 vértices y la misma cantidad de coordenadas X e Y.")
        return

    area_shoelace = 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
    area_trap = abs(trapezoid(y, x))

    m1, m2, m3 = st.columns(3)
    m1.metric("Área (Polígono / Shoelace)", f"{area_shoelace:.2f} m²")
    m2.metric("Referencia Trapecio (|∫y dx|)", f"{area_trap:.2f} m²")
    m3.metric("Vértices", f"{len(x)}")

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Integra numéricamente perfiles o funciones con `scipy.integrate` para validar áreas topográficas.")
        st.code(
            "from scipy.integrate import trapezoid\n"
            "area_trap = abs(trapezoid(y, x))",
            language="python",
        )
