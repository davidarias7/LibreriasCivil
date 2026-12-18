import numpy as np
from sklearn.linear_model import LinearRegression
import streamlit as st


def render():
    st.header("14. `scikit-learn`: Predicción de Resistencia a Compresión")
    st.caption("Entrena un modelo lineal simple con datos de probetas (relación agua/cemento vs f'c).")

    a_c = np.array([0.38, 0.42, 0.46, 0.50, 0.55, 0.60, 0.65]).reshape(-1, 1)
    fc = np.array([38.5, 34.0, 30.2, 26.8, 22.5, 19.1, 16.0])

    modelo = LinearRegression()
    modelo.fit(a_c, fc)

    ac_objetivo = st.slider("Relación agua/cemento (a/c):", 0.35, 0.70, 0.52, step=0.01)
    pred = float(modelo.predict(np.array([[ac_objetivo]]))[0])
    r2 = float(modelo.score(a_c, fc))

    m1, m2, m3 = st.columns(3)
    m1.metric("f'c estimado", f"{pred:.2f} MPa")
    m2.metric("Coeficiente R²", f"{r2:.3f}")
    m3.metric("Pendiente", f"{modelo.coef_[0]:.2f} MPa/(a/c)")

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Ajusta una regresión por mínimos cuadrados (`LinearRegression.fit`) y predice nuevos valores.")
        st.code(
            "from sklearn.linear_model import LinearRegression\n"
            "modelo = LinearRegression().fit(X_train, y_train)\n"
            "pred = modelo.predict([[ac_objetivo]])",
            language="python",
        )
