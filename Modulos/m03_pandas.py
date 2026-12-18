import pandas as pd
import streamlit as st


def render():
    st.header("3. `pandas`: Cartera de Nivelación Topográfica")
    st.caption("Edita las lecturas de mira (Vista Atrás y Vista Adelante) para calcular cotas compensadas.")

    cota_bm = st.number_input("Cota inicial BM-1 (m s.n.m.):", value=2550.000, format="%.3f")

    datos_base = pd.DataFrame({
        "Punto": ["BM-1", "P-1", "P-2", "P-3", "P-4"],
        "Vista_Atras_m": [1.452, 1.820, 0.945, 2.110, 0.000],
        "Vista_Adelante_m": [0.000, 1.125, 2.310, 1.640, 1.985],
    })

    df = st.data_editor(datos_base, num_rows="dynamic", use_container_width=True)

    if len(df) > 0:
        cotas = [cota_bm]
        for i in range(1, len(df)):
            altura_inst = cotas[i - 1] + float(df.loc[i - 1, "Vista_Atras_m"])
            cota_actual = altura_inst - float(df.loc[i, "Vista_Adelante_m"])
            cotas.append(cota_actual)

        df["Cota_m"] = [round(c, 3) for c in cotas]
        df["Desnivel_Acum_m"] = (df["Cota_m"] - cota_bm).round(3)

        m1, m2, m3 = st.columns(3)
        m1.metric("Cota Máxima", f"{df['Cota_m'].max():.3f} m")
        m2.metric("Cota Mínima", f"{df['Cota_m'].min():.3f} m")
        m3.metric("Desnivel Total", f"{df['Cota_m'].iloc[-1] - cota_bm:+.3f} m")

        st.subheader("Cartera Calculada")
        st.dataframe(df, use_container_width=True)

        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("Descargar cartera en CSV", csv, "cartera_nivelacion.csv", "text/csv")

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Estructura datos tabulares en un `DataFrame`, ejecuta operaciones vectorizadas y exporta reportes.")
        st.code(
            "import pandas as pd\n"
            "df['Desnivel_Acum_m'] = df['Cota_m'] - cota_bm\n"
            "cota_max = df['Cota_m'].max()",
            language="python",
        )
