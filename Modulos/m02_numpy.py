import numpy as np
import streamlit as st


def render():
    st.header("2. `numpy`: Resolución de Sistema Estructural $K \\cdot u = F$")
    st.caption("Resuelve desplazamientos nodales en un sistema de 3 resortes acoplados en serie.")

    c1, c2, c3 = st.columns(3)
    k1 = c1.number_input("Rigidez k₁ (kN/m):", min_value=1.0, value=200.0, step=10.0)
    k2 = c2.number_input("Rigidez k₂ (kN/m):", min_value=1.0, value=150.0, step=10.0)
    k3 = c3.number_input("Rigidez k₃ (kN/m):", min_value=1.0, value=100.0, step=10.0)

    f1, f2, f3 = st.columns(3)
    F1 = f1.number_input("Fuerza F₁ (kN):", value=10.0, step=5.0)
    F2 = f2.number_input("Fuerza F₂ (kN):", value=25.0, step=5.0)
    F3 = f3.number_input("Fuerza F₃ (kN):", value=40.0, step=5.0)

    K = np.array([
        [k1 + k2, -k2, 0.0],
        [-k2, k2 + k3, -k3],
        [0.0, -k3, k3],
    ])
    F = np.array([F1, F2, F3])

    det_K = np.linalg.det(K)
    if abs(det_K) < 1e-9:
        st.error("La matriz de rigidez es singular (det ≈ 0). Revisa las rigideces.")
        return

    u = np.linalg.solve(K, F)
    residuo = np.linalg.norm(K @ u - F)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Desplazamiento u₁", f"{u[0]*1000:.2f} mm")
    m2.metric("Desplazamiento u₂", f"{u[1]*1000:.2f} mm")
    m3.metric("Desplazamiento u₃", f"{u[2]*1000:.2f} mm")
    m4.metric("Error ||K·u - F||", f"{residuo:.2e} kN")

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Construye matrices multidimensionales y resuelve sistemas lineales mediante factorización LU (`np.linalg.solve`).")
        st.write("Matriz de rigidez global $K$ (kN/m):")
        st.dataframe(K)
        st.code(
            "import numpy as np\n"
            "K = np.array([[k1+k2, -k2, 0], [-k2, k2+k3, -k3], [0, -k3, k3]])\n"
            "F = np.array([F1, F2, F3])\n"
            "u = np.linalg.solve(K, F)\n"
            "residuo = np.linalg.norm(K @ u - F)",
            language="python",
        )
