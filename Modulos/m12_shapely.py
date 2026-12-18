import matplotlib.pyplot as plt
from shapely.geometry import Polygon
import streamlit as st


def render():
    st.header("12. `shapely`: Intersección de Predios")
    st.caption("Calcula área de unión, intersección y traslape entre dos polígonos prediales.")

    offset_x = st.slider("Desplazamiento en X del Predio B (m):", 0.0, 25.0, 12.0, step=1.0)
    offset_y = st.slider("Desplazamiento en Y del Predio B (m):", -10.0, 15.0, 4.0, step=1.0)

    predio_a = Polygon([(0, 0), (20, 0), (20, 15), (0, 15)])
    predio_b = Polygon([
        (offset_x, offset_y),
        (offset_x + 18, offset_y),
        (offset_x + 18, offset_y + 14),
        (offset_x, offset_y + 14),
    ])

    inter = predio_a.intersection(predio_b)
    union = predio_a.union(predio_b)

    m1, m2, m3 = st.columns(3)
    m1.metric("Área Predio A", f"{predio_a.area:.2f} m²")
    m2.metric("Traslape (Intersección)", f"{inter.area:.2f} m²")
    m3.metric("Área Total (Unión)", f"{union.area:.2f} m²")

    fig, ax = plt.subplots(figsize=(7, 4))
    xa, ya = predio_a.exterior.xy
    xb, yb = predio_b.exterior.xy
    ax.fill(xa, ya, alpha=0.35, label="Predio A")
    ax.fill(xb, yb, alpha=0.35, label="Predio B")
    if not inter.is_empty and inter.area > 0:
        if inter.geom_type == "Polygon":
            xi, yi = inter.exterior.xy
            ax.fill(xi, yi, alpha=0.75, label="Intersección")
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.legend()
    st.pyplot(fig)

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Evalúa operaciones topológicas exactas (intersección, unión y áreas) sobre geometría 2D.")
        st.code(
            "from shapely.geometry import Polygon\n"
            "inter = predio_a.intersection(predio_b)\n"
            "union = predio_a.union(predio_b)",
            language="python",
        )
