import streamlit as st
from Modulos import (
    m01_math,
    m02_numpy,
    m03_pandas,
    m04_matplotlib,
    m05_plotly,
    m06_scipy,
    m07_sympy,
    m08_openpyxl,
    m09_sqlite3,
    m10_fpdf2,
    m11_ezdxf,
    m12_shapely,
    m13_anastruct,
    m14_sklearn,
    m15_streamlit,
)

st.set_page_config(page_title="Arsenal del Ingeniero Civil", layout="wide")

st.sidebar.title("Arsenal del Ingeniero Civil")
st.sidebar.caption("Seleccione una librería en orden progresivo.")

MODULOS = [
    "1. math (Estática escalar)",
    "2. numpy (Álgebra lineal)",
    "3. pandas (Topografía en tablas)",
    "4. matplotlib (Diagramas 2D)",
    "5. plotly (Terreno 3D)",
    "6. scipy (Área de lote irregular)",
    "7. sympy (Derivadas y ecuaciones simbólicas)",
    "8. openpyxl (Planilla Excel)",
    "9. sqlite3 (Base de datos de obra)",
    "10. fpdf2 (Memoria en PDF)",
    "11. ezdxf (Plano CAD automático)",
    "12. shapely (Intersección de predios)",
    "13. anastruct (Análisis estructural)",
    "14. scikit-learn (Predicción de resistencia)",
    "15. streamlit (Controles de interfaz)",
]

seleccion = st.sidebar.selectbox("Módulo activo:", MODULOS)

if seleccion.startswith("1. math"):
    m01_math.render()
elif seleccion.startswith("2. numpy"):
    m02_numpy.render()
elif seleccion.startswith("3. pandas"):
    m03_pandas.render()
elif seleccion.startswith("4. matplotlib"):
    m04_matplotlib.render()
elif seleccion.startswith("5. plotly"):
    m05_plotly.render()
elif seleccion.startswith("6. scipy"):
    m06_scipy.render()
elif seleccion.startswith("7. sympy"):
    m07_sympy.render()
elif seleccion.startswith("8. openpyxl"):
    m08_openpyxl.render()
elif seleccion.startswith("9. sqlite3"):
    m09_sqlite3.render()
elif seleccion.startswith("10. fpdf2"):
    m10_fpdf2.render()
elif seleccion.startswith("11. ezdxf"):
    m11_ezdxf.render()
elif seleccion.startswith("12. shapely"):
    m12_shapely.render()
elif seleccion.startswith("13. anastruct"):
    m13_anastruct.render()
elif seleccion.startswith("14. scikit-learn"):
    m14_sklearn.render()
elif seleccion.startswith("15. streamlit"):
    m15_streamlit.render()
