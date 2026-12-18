from fpdf import FPDF
import streamlit as st


def _limpiar_texto(texto: str) -> str:
    return texto.encode("latin-1", errors="replace").decode("latin-1")


def render():
    st.header("10. `fpdf2`: Memoria Técnica en PDF")
    st.caption("Genera un reporte descargable con datos básicos de proyecto y resumen de cálculo.")

    proyecto = st.text_input("Nombre del proyecto:", "Paso Peatonal - Cuenca")
    responsable = st.text_input("Responsable:", "David Hurtado")
    resumen = st.text_area(
        "Resumen técnico:",
        "Verificación preliminar de cargas, geometría y metrados en entorno Streamlit.",
    )

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 16)
    pdf.cell(0, 10, _limpiar_texto("Memoria Tecnica - Ingenieria Civil"), ln=True)
    pdf.set_font("Helvetica", size=12)
    pdf.ln(4)
    pdf.cell(0, 8, _limpiar_texto(f"Proyecto: {proyecto}"), ln=True)
    pdf.cell(0, 8, _limpiar_texto(f"Responsable: {responsable}"), ln=True)
    pdf.ln(4)
    pdf.multi_cell(0, 7, _limpiar_texto(f"Resumen: {resumen}"))

    salida = pdf.output()
    pdf_bytes = bytes(salida) if isinstance(salida, (bytearray, bytes)) else salida.encode("latin-1")

    st.download_button(
        "Descargar memoria (.pdf)",
        data=pdf_bytes,
        file_name="memoria_tecnica.pdf",
        mime="application/pdf",
    )

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Compone páginas, tipografías y bloques de texto en formato PDF listo para descarga.")
        st.code(
            "from fpdf import FPDF\n"
            "pdf = FPDF()\n"
            "pdf.add_page()\n"
            "pdf.multi_cell(0, 7, texto)",
            language="python",
        )
