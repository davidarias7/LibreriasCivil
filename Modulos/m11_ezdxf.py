import io
import ezdxf
import streamlit as st


def render():
    st.header("11. `ezdxf`: Plano CAD Automático (.dxf)")
    st.caption("Genera un lote rectangular con ejes y descarga el archivo DXF para abrir en AutoCAD.")

    c1, c2 = st.columns(2)
    ancho = c1.number_input("Ancho del lote (m):", min_value=1.0, value=12.0, step=0.5)
    largo = c2.number_input("Largo del lote (m):", min_value=1.0, value=25.0, step=0.5)

    doc = ezdxf.new("R2010")
    msp = doc.modelspace()

    puntos = [(0, 0), (ancho, 0), (ancho, largo), (0, largo)]
    msp.add_lwpolyline(puntos, close=True, dxfattribs={"layer": "LINDERO"})
    msp.add_line((-1.0, 0), (ancho + 1.0, 0), dxfattribs={"layer": "EJES"})
    msp.add_line((0, -1.0), (0, largo + 1.0), dxfattribs={"layer": "EJES"})
    msp.add_text(
        f"Lote {ancho:.2f}x{largo:.2f} m",
        height=0.8,
        dxfattribs={"layer": "TEXTOS"},
    ).set_placement((1.0, largo / 2.0))

    stream = io.StringIO()
    doc.write(stream)
    dxf_bytes = stream.getvalue().encode("utf-8")

    st.metric("Área geométrica", f"{ancho * largo:.2f} m²")
    st.download_button(
        "Descargar plano CAD (.dxf)",
        data=dxf_bytes,
        file_name="plano_lote.dxf",
        mime="application/dxf",
    )

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Crea entidades DXF por capas (`LINDERO`, `EJES`, `TEXTOS`) sin necesitar AutoCAD abierto.")
        st.code(
            "import ezdxf\n"
            "doc = ezdxf.new('R2010')\n"
            "msp = doc.modelspace()\n"
            "msp.add_lwpolyline(puntos, close=True)",
            language="python",
        )
