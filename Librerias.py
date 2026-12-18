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

st.set_page_config(
    page_title="Librerías Civil",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

TEMAS = {
    "Crema + Rojo": {
        "bg": "#F7F3EA",
        "card": "#FFFDF8",
        "panel": "#EFE8DA",
        "border": "#D6CBB8",
        "text": "#1F2937",
        "muted": "#57534E",
        "accent": "#B91C1C",
        "soft": "#FEE2E2",
    },
    "Pizarra + Azul": {
        "bg": "#EEF2F6",
        "card": "#FFFFFF",
        "panel": "#E2E8F0",
        "border": "#CBD5E1",
        "text": "#0F172A",
        "muted": "#475569",
        "accent": "#1D4ED8",
        "soft": "#DBEAFE",
    },
    "Plano + Ámbar": {
        "bg": "#FBF7F0",
        "card": "#FFFFFF",
        "panel": "#F3E8D2",
        "border": "#DEC79B",
        "text": "#292524",
        "muted": "#57534E",
        "accent": "#B45309",
        "soft": "#FEF3C7",
    },
    "Esmeralda Técnico": {
        "bg": "#EFF6F3",
        "card": "#FFFFFF",
        "panel": "#DCECE5",
        "border": "#B7D4C7",
        "text": "#102A22",
        "muted": "#3F5E54",
        "accent": "#0F766E",
        "soft": "#CCFBF1",
    },
}

# (icono, librería, título corto, categoría, salida, módulo)
CATALOGO = [
    ("📐", "math", "Estática escalar", "Cálculo", "Numérico", m01_math),
    ("🧮", "numpy", "Matrices y K·u=F", "Cálculo", "Matricial", m02_numpy),
    ("📊", "pandas", "Topografía en tablas", "Datos", "Tabular", m03_pandas),
    ("📉", "matplotlib", "Diagramas 2D", "Visualización", "Gráfico 2D", m04_matplotlib),
    ("🗺️", "plotly", "Terreno 3D", "Visualización", "Interactivo 3D", m05_plotly),
    ("📈", "scipy", "Área de lote", "Cálculo", "Integración", m06_scipy),
    ("🔣", "sympy", "Ecuaciones simbólicas", "Cálculo", "Simbólico", m07_sympy),
    ("📗", "openpyxl", "Presupuesto Excel", "Exportación", ".xlsx", m08_openpyxl),
    ("🗄️", "sqlite3", "Base de obra", "Persistencia", ".db", m09_sqlite3),
    ("📄", "fpdf2", "Memoria técnica", "Exportación", ".pdf", m10_fpdf2),
    ("📏", "ezdxf", "Plano CAD", "Exportación", ".dxf", m11_ezdxf),
    ("🧩", "shapely", "Predios y áreas", "Geometría", "Vectorial", m12_shapely),
    ("🏛️", "anastruct", "Pórticos y vigas", "Estructuras", "Análisis", m13_anastruct),
    ("🤖", "sklearn", "Predicción f'c", "IA / Datos", "Modelo ML", m14_sklearn),
    ("🎛️", "streamlit", "Controles y estado", "Interfaz", "App Web", m15_streamlit),
]

if "modulo_idx" not in st.session_state:
    st.session_state.modulo_idx = 0
if "tema_nombre" not in st.session_state:
    st.session_state.tema_nombre = "Crema + Rojo"
if "vistos" not in st.session_state:
    st.session_state.vistos = {0}
if "mostrar_ficha" not in st.session_state:
    st.session_state.mostrar_ficha = False

t = TEMAS[st.session_state.tema_nombre]

st.markdown(
    f"""
    <style>
        [data-testid="stSidebar"] {{ display: none; }}
        header[data-testid="stHeader"] {{
            background: transparent;
        }}
        .stApp {{
            background-color: {t["bg"]};
            color: {t["text"]};
        }}
        .block-container {{
            max-width: 1460px;
            padding-top: 3.6rem;
            padding-bottom: 3rem;
        }}
        .header-box {{
            background: {t["card"]};
            border: 1px solid {t["border"]};
            border-top: 5px solid {t["accent"]};
            border-radius: 16px;
            padding: 20px 24px;
            margin-bottom: 18px;
            box-shadow: 0 6px 20px rgba(0,0,0,0.04);
        }}
        .autor-card {{
            background: {t["panel"]};
            border: 1px solid {t["border"]};
            border-left: 5px solid {t["accent"]};
            border-radius: 14px;
            padding: 14px 18px;
            margin-bottom: 18px;
        }}
        .autor-uni {{
            font-size: 0.82rem;
            font-weight: 800;
            letter-spacing: 0.06em;
            color: {t["accent"]};
            text-transform: uppercase;
        }}
        .autor-nom {{
            font-size: 1.08rem;
            font-weight: 700;
            color: {t["text"]};
            margin-top: 2px;
        }}
        .autor-sub {{
            font-size: 0.86rem;
            color: {t["muted"]};
            margin-top: 2px;
        }}
        .nav-box {{
            background: {t["panel"]};
            border: 1px solid {t["border"]};
            border-radius: 16px;
            padding: 16px 18px;
            margin-bottom: 20px;
        }}
        .chip {{
            display: inline-block;
            background: {t["soft"]};
            color: {t["accent"]};
            font-weight: 700;
            font-size: 0.78rem;
            padding: 4px 10px;
            border-radius: 999px;
            margin-right: 6px;
        }}
        .banner-mod {{
            background: {t["card"]};
            border: 1px solid {t["border"]};
            border-radius: 16px;
            padding: 18px 22px;
            margin-bottom: 20px;
            box-shadow: 0 4px 14px rgba(0,0,0,0.03);
        }}
        .stButton > button {{
            min-height: 58px;
            border-radius: 12px !important;
            font-size: 0.96rem !important;
            font-weight: 700 !important;
            padding: 0.55rem 0.65rem !important;
            border: 1px solid {t["border"]} !important;
            line-height: 1.2 !important;
        }}
        .stButton > button[kind="primary"] {{
            border-color: {t["accent"]} !important;
            box-shadow: 0 4px 12px rgba(0,0,0,0.14);
        }}
    </style>
    """,
    unsafe_allow_html=True,
)

# --- ENCABEZADO SUPERIOR + FICHA INSTITUCIONAL A LA DERECHA ---
col_izq, col_der = st.columns([2.25, 1.15], gap="large")

with col_izq:
    st.markdown(
        f"""
        <div class="header-box">
            <span class="chip">Ingeniería Civil</span>
            <span class="chip">15 Librerías</span>
            <span class="chip">Explorados: {len(st.session_state.vistos)}/15</span>
            <div style="font-size:2.15rem;font-weight:800;color:{t["text"]};margin-top:8px;line-height:1.15;">
                🏗️ Librerías Civil
            </div>
            <div style="font-size:0.98rem;color:{t["muted"]};margin-top:6px;">
                Suite interactiva de cálculo, modelado, CAD, bases de datos y predicción aplicada a obra.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col_der:
    st.markdown(
        """
        <div class="autor-card">
            <div class="autor-uni">Universidad Católica de Cuenca</div>
            <div class="autor-nom">David Moises Hurtado Arias</div>
            <div class="autor-sub">Autor · Carrera de Ingeniería Civil · Cuenca</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    c_tema, c_ficha = st.columns([1.4, 1])
    with c_tema:
        tema_elegido = st.selectbox(
            "Tema visual",
            options=list(TEMAS.keys()),
            index=list(TEMAS.keys()).index(st.session_state.tema_nombre),
            label_visibility="collapsed",
        )
        if tema_elegido != st.session_state.tema_nombre:
            st.session_state.tema_nombre = tema_elegido
            st.rerun()
    with c_ficha:
        if st.button(
            "📋 Ficha" if not st.session_state.mostrar_ficha else "🧮 Módulos",
            use_container_width=True,
        ):
            st.session_state.mostrar_ficha = not st.session_state.mostrar_ficha
            st.rerun()

# --- BARRA SUPERIOR DE 15 BOTONES (2 FILAS: 8 + 7) + ATAJOS ---
st.markdown('<div class="nav-box">', unsafe_allow_html=True)
top_nav_1, top_nav_2 = st.columns([3, 2], vertical_alignment="center")
with top_nav_1:
    st.markdown(f"**Selector directo de librerías** · Activo: **M{st.session_state.modulo_idx + 1:02d}**")
with top_nav_2:
    q1, q2, q3 = st.columns(3)
    with q1:
        if st.button("📗 Excel", key="quick_xlsx", use_container_width=True):
            st.session_state.modulo_idx = 7
            st.session_state.vistos.add(7)
            st.rerun()
    with q2:
        if st.button("📄 PDF", key="quick_pdf", use_container_width=True):
            st.session_state.modulo_idx = 9
            st.session_state.vistos.add(9)
            st.rerun()
    with q3:
        if st.button("📏 DXF", key="quick_dxf", use_container_width=True):
            st.session_state.modulo_idx = 10
            st.session_state.vistos.add(10)
            st.rerun()

fila_1 = CATALOGO[:8]
cols_1 = st.columns(len(fila_1), gap="small")
for i, (icono, lib, desc, _, _, _) in enumerate(fila_1):
    activo = i == st.session_state.modulo_idx
    with cols_1[i]:
        if st.button(
            f"{icono}\n{lib}",
            key=f"top_btn_{i}",
            use_container_width=True,
            type="primary" if activo else "secondary",
            help=f"M{i+1:02d} · {desc}",
        ):
            st.session_state.modulo_idx = i
            st.session_state.vistos.add(i)
            st.rerun()

fila_2 = CATALOGO[8:]
cols_2 = st.columns(len(fila_2), gap="small")
for offset, (icono, lib, desc, _, _, _) in enumerate(fila_2):
    i = 8 + offset
    activo = i == st.session_state.modulo_idx
    with cols_2[offset]:
        if st.button(
            f"{icono}\n{lib}",
            key=f"top_btn_{i}",
            use_container_width=True,
            type="primary" if activo else "secondary",
            help=f"M{i+1:02d} · {desc}",
        ):
            st.session_state.modulo_idx = i
            st.session_state.vistos.add(i)
            st.rerun()

st.markdown("</div>", unsafe_allow_html=True)

# --- FICHA GENERAL OPCIONAL (PARA EXPOSICIÓN) ---
if st.session_state.mostrar_ficha:
    st.markdown(
        f"""
        <div class="banner-mod">
            <div style="font-size:1.25rem;font-weight:800;color:{t["text"]};">Ficha del Proyecto · Librerías Civil</div>
            <p style="color:{t["muted"]};margin-top:6px;">
                Desarrollado por <b>David Moises Hurtado Arias</b> en la <b>Universidad Católica de Cuenca</b>.
                Integra 15 librerías de Python organizadas para cálculo numérico, simbólico, visualización 2D/3D,
                generación de entregables (Excel, PDF, DXF), geometría computacional, análisis estructural y aprendizaje automático.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# --- MÓDULO ACTIVO ---
icono_act, lib_act, desc_act, cat_act, salida_act, mod_act = CATALOGO[st.session_state.modulo_idx]
st.markdown(
    f"""
    <div class="banner-mod">
        <div style="font-size:0.85rem;font-weight:800;color:{t["accent"]};text-transform:uppercase;letter-spacing:0.05em;">
            {cat_act} · Salida: {salida_act} · Módulo {st.session_state.modulo_idx + 1} de 15 · {st.session_state.tema_nombre}
        </div>
        <div style="font-size:1.85rem;font-weight:800;color:{t["text"]};margin-top:4px;">
            {icono_act} {lib_act} — {desc_act}
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

mod_act.render()
