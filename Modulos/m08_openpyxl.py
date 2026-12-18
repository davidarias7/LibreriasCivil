from io import BytesIO
from openpyxl import Workbook
import streamlit as st


def render():
    st.header("8. `openpyxl`: Generación de Planilla Excel")
    st.caption("Crea un archivo `.xlsx` de metrados con fórmula dinámica de subtotal.")

    col1, col2, col3 = st.columns(3)
    partida = col1.text_input("Partida:", "Hormigón f'c=210 kg/cm²")
    cantidad = col2.number_input("Metrado (m³):", min_value=0.0, value=18.5, step=0.5)
    pu = col3.number_input("Precio unitario (USD):", min_value=0.0, value=145.0, step=5.0)

    subtotal = cantidad * pu
    st.metric("Subtotal estimado", f"${subtotal:,.2f}")

    wb = Workbook()
    ws = wb.active
    ws.title = "Metrados"
    ws.append(["Partida", "Metrado", "PU (USD)", "Subtotal (USD)"])
    ws.append([partida, cantidad, pu, "=B2*C2"])

    buffer = BytesIO()
    wb.save(buffer)
    buffer.seek(0)

    st.download_button(
        "Descargar planilla Excel (.xlsx)",
        data=buffer,
        file_name="metrados_obra.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Construye libros Excel nativos e inserta fórmulas (`=B2*C2`) en memoria.")
        st.code(
            "from openpyxl import Workbook\n"
            "wb = Workbook()\n"
            "ws = wb.active\n"
            "ws.append([partida, cantidad, pu, '=B2*C2'])",
            language="python",
        )
