import math
import streamlit as st


def render():
    st.header("1. `math`: Descomposición de Fuerzas en un Tensor")
    st.caption("Edite la magnitud de la fuerza y el ángulo de inclinación del cable.")

    col1, col2 = st.columns(2)
    F = col1.number_input("Fuerza en el cable F (kN):", min_value=0.0, value=85.0, step=1.0)
    theta_deg = col2.slider("Ángulo de inclinación θ (°):", min_value=0, max_value=90, value=35)

    theta_rad = math.radians(theta_deg)
    Fx = F * math.cos(theta_rad)
    Fy = F * math.sin(theta_rad)
    R = math.hypot(Fx, Fy)

    m1, m2, m3 = st.columns(3)
    m1.metric("Componente Horizontal (Fx)", f"{Fx:.2f} kN")
    m2.metric("Componente Vertical (Fy)", f"{Fy:.2f} kN")
    m3.metric("Verificación √(Fx² + Fy²)", f"{R:.2f} kN")

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Convierte ángulos a radianes y evalúa funciones trigonométricas escalares.")
        st.latex(rf"F_x = {F:.2f}\cos({theta_deg}^\circ) = {Fx:.2f}\text{{ kN}} \quad|\quad F_y = {F:.2f}\sin({theta_deg}^\circ) = {Fy:.2f}\text{{ kN}}")
        st.info(
            f"Proceso paso a paso: 1) Convierte {theta_deg}° a {theta_rad:.4f} rad. "
            f"2) Calcula Fx y Fy. 3) Verifica la resultante con math.hypot()."
        )
        st.code(
            f"import math\n"
            f"angulo_rad = math.radians({theta_deg})\n"
            f"Fx = {F} * math.cos(angulo_rad)\n"
            f"Fy = {F} * math.sin(angulo_rad)\n"
            f"resultante = math.hypot(Fx, Fy)",
            language="python",
        )
