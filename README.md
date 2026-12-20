# Análisis de Graduados de Educación Superior en Colombia (2021–2025)

## Descripción del proyecto

Solución de ciencia de datos y visualización interactiva para explorar, analizar y consultar la información oficial de estudiantes graduados de las Instituciones de Educación Superior (IES) en Colombia durante el periodo **2021–2025**.

El proyecto integra cinco bases anuales del Sistema Nacional de Información de la Educación Superior (SNIES), homologa sus estructuras, categorías y códigos geográficos DANE, y disponibiliza los resultados en un cuaderno Jupyter y una aplicación web interactiva desarrollada con Streamlit.

## Objetivos

- Consolidar e integrar los registros oficiales de graduados de 2021 a 2025 sin modificar los archivos Excel originales.
- Homologar nombres de columnas, categorías de texto (`SEXO`, `IES ACREDITADA`, `PROGRAMA ACREDITADO`, `NIVEL ACADÉMICO`, `PROGRAMA ACADÉMICO`) y territorios por código DANE.
- Analizar la evolución temporal, institucional, académica, sociodemográfica y geográfica de los graduados en Colombia.
- Proveer una aplicación web interactiva con filtros dependientes, indicadores KPI, gráficos en Plotly y exportación de consultas filtradas en CSV y Excel.

## Fuentes de información y periodo de estudio

- **Fuente**: Archivos oficiales SNIES (`Estudiantes Graduados 2021.xlsx` a `Estudiantes Graduados 2025.xlsx`).
- **Periodo de estudio**: Años **2021, 2022, 2023, 2024 y 2025**.

## Variables utilizadas

- `INSTITUCIÓN DE EDUCACIÓN SUPERIOR (IES)`
- `MUNICIPIO DE DOMICILIO DE LA IES`
- `IES ACREDITADA`
- `CÓDIGO SNIES DEL PROGRAMA`
- `PROGRAMA ACADÉMICO`
- `PROGRAMA ACREDITADO`
- `NIVEL ACADÉMICO`
- `DEPARTAMENTO DE OFERTA DEL PROGRAMA`
- `SEXO`
- `Año`
- `SEMESTRE`
- `Total graduados`

## Tecnologías utilizadas

- **Python**
- **Pandas** y **NumPy**
- **OpenPyXL** y **XlsxWriter**
- **Joblib**
- **Matplotlib** y **Seaborn**
- **Plotly**
- **Streamlit**
- **Jupyter**

## Estructura del repositorio

```text
Graduados_IES_2021_2015_Colombia/
├── Analisis_egresados_año.ipynb
├── app.py
├── requirements.txt
├── README.md
├── graduados_consolidado_2021_2025.csv
├── graduados_consolidado_2021_2025.joblib
├── filtros_graduados.joblib
├── Estudiantes Graduados 2021.xlsx
├── Estudiantes Graduados 2022.xlsx
├── Estudiantes Graduados 2023.xlsx
├── Estudiantes Graduados 2024.xlsx
└── Estudiantes Graduados 2025.xlsx
```

## Instalación

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/jaen121/Graduados_IES_2021_2015_Colombia.git
   cd Graduados_IES_2021_2015_Colombia
   ```
2. Instalar las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Ejecución del notebook

Para ejecutar el análisis exploratorio y regenerar la base consolidada:

```bash
jupyter nbconvert --to notebook --execute --inplace Analisis_egresados_año.ipynb
```

## Ejecución de la aplicación Streamlit

Para iniciar la aplicación web localmente:

```bash
streamlit run app.py
```

## Publicación

- **Repositorio GitHub**: https://github.com/jaen121/Graduados_IES_2021_2015_Colombia
- **Streamlit Community Cloud**: Desplegada desde la rama `main` con archivo principal `app.py` y dependencias en `requirements.txt`.
