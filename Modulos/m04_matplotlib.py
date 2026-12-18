import numpy as np
import matplotlib.pyplot as plt
import streamlit as st


def render():
    st.header("4. `matplotlib`: Diagramas de Cortante $V(x)$ y Momento Flector $M(x)$")
    st.caption("Viga simplemente apoyada de luz L sometida a carga uniformemente distribuida q.")

    c1, c2 = st.columns(2)
    L = c1.number_input("Luz de la viga L (m):", min_value=1.0, value=6.0, step=0.5)
    q = c2.number_input("Carga distribuida q (kN/m):", min_value=0.0, value=12.0, step=1.0)

    x = np.linspace(0, L, 200)
    R = q * L / 2.0
    V = R - q * x
    M = R * x - 0.5 * q * (x ** 2)

    m1, m2, m3 = st.columns(3)
    m1.metric("Reacción en Apoyos (Ra = Rb)", f"{R:.2f} kN")
    m2.metric("Cortante Máximo |Vmax|", f"{R:.2f} kN")
    m3.metric("Momento Máximo (Mmax = qL²/8)", f"{q * L**2 / 8:.2f} kN·m")

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
    ax1.plot(x, V, color="#1f77b4", lw=2)
    ax1.fill_between(x, V, color="#1f77b4", alpha=0.2)
    ax1.axhline(0, color="black", lw=0.8)
    ax1.set_ylabel("Cortante V (kN)")
    ax1.grid(True, linestyle="--", alpha=0.5)

    ax2.plot(x, M, color="#d62728", lw=2)
    ax2.fill_between(x, M, color="#d62728", alpha=0.2)
    ax2.axhline(0, color="black", lw=0.8)
    ax2.invert_yaxis()
    ax2.set_ylabel("Momento M (kN·m)")
    ax2.set_xlabel("Posición x (m)")
    ax2.grid(True, linestyle="--", alpha=0.5)

    plt.tight_layout()
    st.pyplot(fig)

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Genera gráficos científicos 2D de alta precisión con subgráficos, rellenos de área y ejes invertidos para convención estructural.")
        st.code(
            "import matplotlib.pyplot as plt\n"
            "fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)\n"
            "ax1.fill_between(x, V, alpha=0.2)\n"
            "ax2.invert_yaxis()",
            language="python",
        )
