import sqlite3
import pandas as pd
import streamlit as st


def render():
    st.header("9. `sqlite3`: Base de Datos de Obra")
    st.caption("Registra controles de calidad en una base local `obra.db` y consulta el historial.")

    db_path = "obra.db"
    conn = sqlite3.connect(db_path)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS ensayos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            elemento TEXT NOT NULL,
            fc_mpa REAL NOT NULL,
            estado TEXT NOT NULL
        )
        """
    )
    conn.commit()

    with st.form("form_ensayo", clear_on_submit=True):
        c1, c2, c3 = st.columns(3)
        elemento = c1.text_input("Elemento estructural:", "Columna C-1")
        fc_mpa = c2.number_input("Resistencia ensayo (MPa):", min_value=1.0, value=22.4, step=0.5)
        estado = c3.selectbox("Estado:", ["Aprobado", "Observado", "Rechazado"])
        enviar = st.form_submit_button("Guardar registro")

    if enviar:
        cur.execute(
            "INSERT INTO ensayos (elemento, fc_mpa, estado) VALUES (?, ?, ?)",
            (elemento, fc_mpa, estado),
        )
        conn.commit()
        st.success("Registro guardado en `obra.db`.")

    df = pd.read_sql_query("SELECT id, elemento, fc_mpa, estado FROM ensayos ORDER BY id DESC", conn)
    conn.close()

    st.dataframe(df, use_container_width=True)

    with st.expander("¿Qué está haciendo Python internamente? (Ver proceso y código)"):
        st.markdown("**Rol de la librería:** Ejecuta SQL embebido sin servidor externo para persistir registros de obra.")
        st.code(
            "import sqlite3\n"
            "conn = sqlite3.connect('obra.db')\n"
            "cur.execute('INSERT INTO ensayos ...')",
            language="python",
        )
