import streamlit as st
import sympy as sp


def render():
    st.header("7. `sympy`: Derivadas y Ecuaciones Simbólicas")
    st.caption("Calcula pendiente de deflexión y momento flector simbólico respecto a $x$.")

    expr_txt = st.text_input("Función M(x) o y(x) en términos de x:", "6*x**2 - x**3")
    x = sp.Symbol("x", real=True)

    try:
        expr = sp.sympify(expr_txt)
    except Exception as exc:
        st.error(f"Expresión inválida: {exc}")
        return

    derivada = sp.diff(expr, x)
    integral = sp.integrate(expr, x)
    raices = sp.solve(sp.Eq(derivada, 0), x)

    st.latex(rf"f(x) = {sp.latex(expr)}")
    st.latex(rf"f'(x) = {sp.latex(derivada)}")
    st.latex(rf"\int f(x)\,dx = {sp.latex(integral)} + C")
    st.write(f"Puntos críticos (f'(x) = 0): `{raices}`")

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Manipula expresiones algebraicas exactas sin redondeo flotante.")
        st.code(
            "import sympy as sp\n"
            "x = sp.Symbol('x')\n"
            "expr = sp.sympify(expr_txt)\n"
            "derivada = sp.diff(expr, x)",
            language="python",
        )
