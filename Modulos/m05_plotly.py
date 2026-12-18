import numpy as np
import plotly.graph_objects as go
import streamlit as st


def render():
    st.header("5. `plotly`: Modelo Digital de Terreno 3D (MDT)")
    st.caption("Superficie topográfica interactiva para análisis de relieve y pendiente.")

    c1, c2 = st.columns(2)
    amplitud = c1.slider("Relieve / Desnivel del terreno (m):", 2.0, 25.0, 10.0)
    cota_base = c2.number_input("Cota base de referencia (m):", value=2500.0, step=10.0)

    x = np.linspace(0, 100, 50)
    y = np.linspace(0, 100, 50)
    X, Y = np.meshgrid(x, y)
    Z = cota_base + amplitud * np.sin(X / 20.0) * np.cos(Y / 20.0) + 0.05 * X

    fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale="Earth")])
    fig.update_layout(
        scene=dict(
            xaxis_title="Este X (m)",
            yaxis_title="Norte Y (m)",
            zaxis_title="Cota Z (m)",
        ),
        margin=dict(l=0, r=0, b=0, t=30),
        height=500,
    )
    st.plotly_chart(fig, use_container_width=True)

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Renderiza mallas tridimensionales interactivas (rotación, zoom y lectura de coordenadas en tiempo real).")
        st.code(
            "import plotly.graph_objects as go\n"
            "fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale='Earth')])\n"
            "st.plotly_chart(fig)",
            language="python",
        )
