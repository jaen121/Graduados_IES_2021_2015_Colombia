import io
import os
import joblib
import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

# Configuración de página
st.set_page_config(
    page_title="Graduados IES Colombia (2021–2025)",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Estilos institucionales (azul oscuro, azul claro, fondo claro)
st.markdown(
    """
    <style>
        .main { background-color: #f8fafc; }
        .block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
        h1, h2, h3 { color: #0f2c59; }
        div[data-testid="stMetric"] {
            background-color: #ffffff;
            border: 1px solid #dbeafe;
            border-left: 5px solid #1e40af;
            border-radius: 8px;
            padding: 12px 16px;
            box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
        }
        div[data-testid="stMetricLabel"] { color: #1e3a8a; font-weight: 600; }
        div[data-testid="stMetricValue"] { color: #0f2c59; }
    </style>
    """,
    unsafe_allow_html=True,
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "graduados_consolidado_2021_2025.joblib")
FILTROS_PATH = os.path.join(BASE_DIR, "filtros_graduados.joblib")

PALETA_AZUL = ["#0f2c59", "#1e40af", "#2563eb", "#3b82f6", "#60a5fa", "#93c5fd"]

FILTROS_CONFIG = [
    ("INSTITUCIÓN DE EDUCACIÓN SUPERIOR (IES)", "Institución de Educación Superior"),
    ("MUNICIPIO DE DOMICILIO DE LA IES", "Municipio de domicilio de la IES"),
    ("IES ACREDITADA", "IES acreditada"),
    ("CÓDIGO SNIES DEL PROGRAMA", "Código SNIES del programa"),
    ("PROGRAMA ACADÉMICO", "Programa académico"),
    ("PROGRAMA ACREDITADO", "Programa acreditado"),
    ("NIVEL ACADÉMICO", "Nivel académico"),
    ("DEPARTAMENTO DE OFERTA DEL PROGRAMA", "Departamento de oferta del programa"),
    ("SEXO", "Sexo"),
    ("Año", "Año"),
    ("SEMESTRE", "Semestre"),
]


@st.cache_data(show_spinner="Cargando base de datos de graduados...")
def cargar_datos():
    df_data = joblib.load(DATA_PATH)
    filtros_data = joblib.load(FILTROS_PATH) if os.path.exists(FILTROS_PATH) else {}
    return df_data, filtros_data


def convertir_excel(df_export: pd.DataFrame) -> bytes:
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="xlsxwriter") as writer:
        df_export.to_excel(writer, index=False, sheet_name="Graduados")
    return buffer.getvalue()


df, _ = cargar_datos()

# Encabezado principal
st.title("ANÁLISIS DE GRADUADOS DE EDUCACIÓN SUPERIOR EN COLOMBIA (2021-2025)")
st.markdown(
    "Exploración, análisis y visualización de información de graduados de las Instituciones de Educación Superior en Colombia."
)

# Menú lateral de filtros dependientes
st.sidebar.header("Filtros de consulta")

if st.sidebar.button("Restablecer todos los filtros", use_container_width=True):
    for col, _ in FILTROS_CONFIG:
        st.session_state[f"filtro_{col}"] = []
    st.rerun()

df_filtrado = df.copy()
for col, etiqueta in FILTROS_CONFIG:
    opciones = sorted(df_filtrado[col].dropna().unique().tolist())
    key = f"filtro_{col}"
    if key in st.session_state:
        st.session_state[key] = [v for v in st.session_state[key] if v in opciones]
    seleccion = st.sidebar.multiselect(
        etiqueta,
        options=opciones,
        key=key,
        placeholder="Todas las opciones",
    )
    if seleccion:
        df_filtrado = df_filtrado[df_filtrado[col].isin(seleccion)]

if df_filtrado.empty:
    st.warning("No hay registros que coincidan con los filtros seleccionados. Ajusta o restablece los filtros.")
    st.stop()

# 1 y 2. Indicadores generales (KPIs)
st.subheader("Indicadores Generales")
total_grad = int(df_filtrado["Total graduados"].sum())
num_ies = int(df_filtrado["INSTITUCIÓN DE EDUCACIÓN SUPERIOR (IES)"].nunique())
num_prog = int(df_filtrado["PROGRAMA ACADÉMICO"].nunique())
num_depto = int(df_filtrado["DEPARTAMENTO DE OFERTA DEL PROGRAMA"].nunique())

sexo_norm = df_filtrado["SEXO"].astype(str).str.lower()
total_hombres = int(df_filtrado.loc[sexo_norm.str.contains("hombre|masculino", na=False), "Total graduados"].sum())
total_mujeres = int(df_filtrado.loc[sexo_norm.str.contains("mujer|femenino", na=False), "Total graduados"].sum())

c1, c2, c3 = st.columns(3)
c1.metric("Total de graduados", f"{total_grad:,}")
c2.metric("Instituciones (IES)", f"{num_ies:,}")
c3.metric("Programas académicos", f"{num_prog:,}")

c4, c5, c6 = st.columns(3)
c4.metric("Departamentos con oferta", f"{num_depto:,}")
c5.metric("Graduados hombres", f"{total_hombres:,}")
c6.metric("Graduadas mujeres", f"{total_mujeres:,}")

st.divider()

# 3. Evolución temporal
st.subheader("Evolución Temporal")
col_t1, col_t2 = st.columns(2)

with col_t1:
    ev_anual = df_filtrado.groupby("Año", as_index=False)["Total graduados"].sum()
    fig_anual = px.line(
        ev_anual,
        x="Año",
        y="Total graduados",
        markers=True,
        title="1. Evolución anual de graduados",
        color_discrete_sequence=["#0f2c59"],
    )
    fig_anual.update_xaxes(dtick=1)
    fig_anual.update_layout(template="plotly_white")
    st.plotly_chart(fig_anual, use_container_width=True)

with col_t2:
    sem_df = df_filtrado.groupby("SEMESTRE", as_index=False)["Total graduados"].sum()
    sem_df["SEMESTRE"] = sem_df["SEMESTRE"].astype(str)
    fig_sem = px.bar(
        sem_df,
        x="SEMESTRE",
        y="Total graduados",
        title="7. Graduados por semestre",
        color_discrete_sequence=["#2563eb"],
        text_auto=",",
    )
    fig_sem.update_layout(template="plotly_white")
    st.plotly_chart(fig_sem, use_container_width=True)

col_t3, col_t4 = st.columns(2)

with col_t3:
    anual_sexo = df_filtrado.groupby(["Año", "SEXO"], as_index=False)["Total graduados"].sum()
    fig_anual_sexo = px.bar(
        anual_sexo,
        x="Año",
        y="Total graduados",
        color="SEXO",
        barmode="group",
        title="10. Comparación anual de graduados por sexo",
        color_discrete_sequence=PALETA_AZUL,
    )
    fig_anual_sexo.update_xaxes(dtick=1)
    fig_anual_sexo.update_layout(template="plotly_white")
    st.plotly_chart(fig_anual_sexo, use_container_width=True)

with col_t4:
    anual_nivel = df_filtrado.groupby(["Año", "NIVEL ACADÉMICO"], as_index=False)["Total graduados"].sum()
    fig_anual_nivel = px.bar(
        anual_nivel,
        x="Año",
        y="Total graduados",
        color="NIVEL ACADÉMICO",
        barmode="stack",
        title="11. Comparación anual por nivel académico",
        color_discrete_sequence=PALETA_AZUL,
    )
    fig_anual_nivel.update_xaxes(dtick=1)
    fig_anual_nivel.update_layout(template="plotly_white")
    st.plotly_chart(fig_anual_nivel, use_container_width=True)

# 4 y 5. Análisis por instituciones y programas académicos
st.subheader("Análisis por Instituciones y Programas Académicos")
col_ip1, col_ip2 = st.columns(2)

with col_ip1:
    top_ies = (
        df_filtrado.groupby("INSTITUCIÓN DE EDUCACIÓN SUPERIOR (IES)", as_index=False)["Total graduados"]
        .sum()
        .nlargest(10, "Total graduados")
        .sort_values("Total graduados")
    )
    fig_ies = px.bar(
        top_ies,
        x="Total graduados",
        y="INSTITUCIÓN DE EDUCACIÓN SUPERIOR (IES)",
        orientation="h",
        title="5. Diez instituciones con mayor número de graduados",
        color_discrete_sequence=["#0f2c59"],
    )
    fig_ies.update_layout(template="plotly_white", yaxis_title="")
    st.plotly_chart(fig_ies, use_container_width=True)

with col_ip2:
    top_prog = (
        df_filtrado.groupby("PROGRAMA ACADÉMICO", as_index=False)["Total graduados"]
        .sum()
        .nlargest(10, "Total graduados")
        .sort_values("Total graduados")
    )
    fig_prog = px.bar(
        top_prog,
        x="Total graduados",
        y="PROGRAMA ACADÉMICO",
        orientation="h",
        title="6. Diez programas académicos con mayor número de graduados",
        color_discrete_sequence=["#1e40af"],
    )
    fig_prog.update_layout(template="plotly_white", yaxis_title="")
    st.plotly_chart(fig_prog, use_container_width=True)

col_ac1, col_ac2 = st.columns(2)

with col_ac1:
    ies_ac = df_filtrado.groupby("IES ACREDITADA", as_index=False)["Total graduados"].sum()
    fig_ies_ac = px.pie(
        ies_ac,
        names="IES ACREDITADA",
        values="Total graduados",
        hole=0.45,
        title="8. Graduados según acreditación institucional",
        color_discrete_sequence=PALETA_AZUL,
    )
    st.plotly_chart(fig_ies_ac, use_container_width=True)

with col_ac2:
    prog_ac = df_filtrado.groupby("PROGRAMA ACREDITADO", as_index=False)["Total graduados"].sum()
    fig_prog_ac = px.pie(
        prog_ac,
        names="PROGRAMA ACREDITADO",
        values="Total graduados",
        hole=0.45,
        title="9. Graduados según acreditación del programa",
        color_discrete_sequence=PALETA_AZUL,
    )
    st.plotly_chart(fig_prog_ac, use_container_width=True)

# 6. Análisis sociodemográfico
st.subheader("Análisis Sociodemográfico")
col_sd1, col_sd2 = st.columns(2)

with col_sd1:
    sexo_df = df_filtrado.groupby("SEXO", as_index=False)["Total graduados"].sum()
    fig_sexo = px.pie(
        sexo_df,
        names="SEXO",
        values="Total graduados",
        hole=0.4,
        title="2. Graduados por sexo",
        color_discrete_sequence=["#0f2c59", "#60a5fa", "#93c5fd"],
    )
    st.plotly_chart(fig_sexo, use_container_width=True)

with col_sd2:
    nivel_df = (
        df_filtrado.groupby("NIVEL ACADÉMICO", as_index=False)["Total graduados"]
        .sum()
        .sort_values("Total graduados", ascending=False)
    )
    fig_nivel = px.bar(
        nivel_df,
        x="NIVEL ACADÉMICO",
        y="Total graduados",
        title="3. Graduados por nivel académico",
        color_discrete_sequence=["#2563eb"],
        text_auto=",",
    )
    fig_nivel.update_layout(template="plotly_white")
    st.plotly_chart(fig_nivel, use_container_width=True)

# 7. Análisis geográfico
st.subheader("Análisis Geográfico")
depto_df = (
    df_filtrado.groupby("DEPARTAMENTO DE OFERTA DEL PROGRAMA", as_index=False)["Total graduados"]
    .sum()
    .sort_values("Total graduados", ascending=False)
)
col_g1, col_g2 = st.columns(2)

with col_g1:
    fig_depto = px.bar(
        depto_df.head(15).sort_values("Total graduados"),
        x="Total graduados",
        y="DEPARTAMENTO DE OFERTA DEL PROGRAMA",
        orientation="h",
        title="4. Graduados por departamento (Top 15)",
        color_discrete_sequence=["#1e40af"],
    )
    fig_depto.update_layout(template="plotly_white", yaxis_title="")
    st.plotly_chart(fig_depto, use_container_width=True)

with col_g2:
    fig_treemap = px.treemap(
        depto_df,
        path=["DEPARTAMENTO DE OFERTA DEL PROGRAMA"],
        values="Total graduados",
        title="12. Distribución geográfica por departamento",
        color="Total graduados",
        color_continuous_scale="Blues",
    )
    st.plotly_chart(fig_treemap, use_container_width=True)

st.divider()

# 8. Consulta y descarga de datos
st.subheader("CONSULTA DETALLADA DE GRADUADOS")

busqueda = st.text_input(
    "Buscar por institución o programa académico:",
    placeholder="Escribe parte del nombre de la IES o del programa...",
)

df_tabla = df_filtrado
if busqueda.strip():
    patron = busqueda.strip()
    mask = (
        df_tabla["INSTITUCIÓN DE EDUCACIÓN SUPERIOR (IES)"].astype(str).str.contains(patron, case=False, na=False)
        | df_tabla["PROGRAMA ACADÉMICO"].astype(str).str.contains(patron, case=False, na=False)
    )
    df_tabla = df_tabla[mask]

st.caption(f"Registros mostrados: {len(df_tabla):,} | Total graduados en la consulta: {int(df_tabla['Total graduados'].sum()):,}")
st.dataframe(df_tabla.head(1000), use_container_width=True, hide_index=True)

col_d1, col_d2 = st.columns(2)
with col_d1:
    csv_bytes = df_tabla.to_csv(index=False, encoding="utf-8-sig").encode("utf-8-sig")
    st.download_button(
        label="Descargar resultados en CSV",
        data=csv_bytes,
        file_name="graduados_filtrados.csv",
        mime="text/csv",
        use_container_width=True,
    )

with col_d2:
    if len(df_tabla) <= 100000:
        excel_bytes = convertir_excel(df_tabla)
        st.download_button(
            label="Descargar resultados en Excel (.xlsx)",
            data=excel_bytes,
            file_name="graduados_filtrados.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True,
        )
    else:
        st.info("Para exportar a Excel (.xlsx), filtra a 100,000 registros o menos (usa CSV para descargas masivas).")
