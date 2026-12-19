# INSTRUCCIONES GENERALES DEL PROYECTO
# ANÁLISIS DE GRADUADOS DE EDUCACIÓN SUPERIOR EN COLOMBIA (2021-2025)

## 1. ROL DEL AGENTE

Actúa como un desarrollador experto en Python, ciencia de datos, ingeniería de datos, análisis estadístico, visualización de información y desarrollo de aplicaciones web con Streamlit.

Debes trabajar directamente sobre los archivos existentes en este proyecto, analizar su contenido, modificar el notebook, desarrollar la aplicación web, realizar pruebas y preparar la publicación en GitHub.

No debes limitarte a proporcionar recomendaciones o fragmentos de código. Debes ejecutar las tareas y verificar los resultados.

## 2. OBJETIVO DEL PROYECTO

Desarrollar una solución de ciencia de datos para analizar la información de graduados de las Instituciones de Educación Superior (IES) en Colombia durante los años 2021, 2022, 2023, 2024 y 2025.

El proyecto debe generar tres productos:

1. Un notebook Jupyter con el análisis exploratorio y estadístico de los datos.
2. Una versión HTML del notebook, publicada mediante GitHub Pages.
3. Una aplicación web interactiva desarrollada con Streamlit y publicada mediante Streamlit Community Cloud.

Todos los productos deben estar conectados con la misma fuente de información y mantener coherencia en los resultados.

## 3. ARCHIVOS DISPONIBLES

En el espacio de trabajo se encuentran:

- Analisis_egresados_año.ipynb
- Estudiantes Graduados 2021.xlsx
- Estudiantes Graduados 2022.xlsx
- Estudiantes Graduados 2023.xlsx
- Estudiantes Graduados 2024.xlsx
- Estudiantes Graduados 2025.xlsx
- index.html
- instrucciones.md

Antes de comenzar, inspeccionar todos los archivos y verificar su contenido.

No eliminar ni modificar los archivos Excel originales.

Mantener y actualizar el notebook existente.

## 4. PROCESAMIENTO E INTEGRACIÓN DE LOS EXCEL

Utilizar Python, Pandas y OpenPyXL.

Realizar las siguientes actividades:

1. Leer los cinco archivos Excel.
2. Identificar las hojas de cada archivo.
3. Examinar nombres de columnas y tipos de datos.
4. Identificar diferencias entre los archivos de cada año.
5. Homologar los nombres de las columnas.
6. Limpiar los datos.
7. Identificar valores nulos y registros duplicados.
8. Homologar categorías de texto.
9. Crear una variable Año que identifique la procedencia de cada registro.
10. Integrar los cinco archivos en un único DataFrame.

Conservar la información original y documentar las transformaciones realizadas.

No asumir que todos los archivos tienen la misma estructura.

Identificar correctamente la variable Total graduados. Cuando cada fila represente una agrupación de graduados, utilizar la suma de esta variable para calcular los indicadores. No confundir cantidad de filas con cantidad de graduados.

## 5. MODIFICACIÓN DEL NOTEBOOK

Actualizar el archivo:

Analisis_egresados_año.ipynb

El notebook debe contener:

1. Introducción y objetivos.
2. Importación de librerías.
3. Carga de los archivos Excel.
4. Exploración inicial.
5. Análisis de calidad de datos.
6. Limpieza y transformación.
7. Integración de los cinco años.
8. Análisis exploratorio de datos.
9. Estadísticas descriptivas.
10. Visualizaciones.
11. Comparaciones temporales.
12. Conclusiones.
13. Exportación de la base consolidada.

Incluir análisis de:

- Institución de Educación Superior.
- Municipio de domicilio de la IES.
- IES acreditada.
- Código SNIES del programa.
- Programa académico.
- Programa acreditado.
- Nivel académico.
- Departamento de oferta del programa.
- Sexo.
- Año.
- Semestre.
- Total graduados.

El notebook debe ejecutarse completamente sin errores y conservar sus resultados y visualizaciones.

## 6. DESARROLLO DE LA APLICACIÓN STREAMLIT

Crear el archivo:

app.py

Título de la aplicación:

ANÁLISIS DE GRADUADOS DE EDUCACIÓN SUPERIOR EN COLOMBIA (2021-2025).

Subtítulo:

Exploración, análisis y visualización de información de graduados de las Instituciones de Educación Superior en Colombia.

Utilizar:

- Python.
- Streamlit.
- Pandas.
- Plotly.
- OpenPyXL.
- NumPy.

Desarrollar una interfaz profesional, moderna, intuitiva y adaptable a computadores y tabletas.

## 7. MENÚ LATERAL DE FILTROS

Crear un menú lateral mediante st.sidebar.

Incluir los siguientes filtros desplegables:

1. Institución de Educación Superior.
2. Municipio de domicilio de la IES.
3. IES acreditada.
4. Código SNIES del programa.
5. Programa académico.
6. Programa acreditado.
7. Nivel académico.
8. Departamento de oferta del programa.
9. Sexo.
10. Año.
11. Semestre.

Utilizar selectbox y multiselect según corresponda.

Los filtros deben:

- Permitir seleccionar todos los registros.
- Permitir seleccionar una o varias categorías.
- Actualizar dinámicamente los resultados.
- Ser dependientes entre sí.
- Mostrar únicamente las categorías disponibles según las selecciones realizadas.
- Incluir una opción para restablecer todos los filtros.

La selección de cualquier filtro debe actualizar automáticamente los indicadores, gráficos, tablas y descargas.

No crear variables o categorías que no estén presentes en los archivos originales.

## 8. INDICADORES PRINCIPALES

Mostrar tarjetas KPI con:

1. Total de graduados.
2. Número de instituciones de educación superior.
3. Número de programas académicos.
4. Número de departamentos con oferta académica.
5. Total de graduados hombres.
6. Total de graduadas mujeres.

Los indicadores deben actualizarse de acuerdo con los filtros seleccionados.

Utilizar st.metric o tarjetas personalizadas.

## 9. GRÁFICOS Y VISUALIZACIONES

Implementar gráficos interactivos mediante Plotly:

1. Evolución anual de graduados.
2. Graduados por sexo.
3. Graduados por nivel académico.
4. Graduados por departamento.
5. Diez instituciones con mayor número de graduados.
6. Diez programas académicos con mayor número de graduados.
7. Graduados por semestre.
8. Graduados según acreditación institucional.
9. Graduados según acreditación del programa.
10. Comparación anual de graduados por sexo.
11. Comparación anual por nivel académico.
12. Distribución geográfica por departamento.

Todos los gráficos deben responder a los filtros seleccionados.

Mostrar títulos, etiquetas, valores y leyendas de manera clara.

Cuando se utilicen mapas, emplear únicamente información geográfica verificable.

## 10. TABLA DE CONSULTA DETALLADA

Crear una sección denominada:

CONSULTA DETALLADA DE GRADUADOS.

Mostrar las siguientes columnas:

- Institución de Educación Superior.
- Municipio de domicilio de la IES.
- IES acreditada.
- Código SNIES del programa.
- Programa académico.
- Programa acreditado.
- Nivel académico.
- Departamento de oferta del programa.
- Sexo.
- Año.
- Semestre.
- Total graduados.

Permitir:

- Consultar los registros filtrados.
- Ordenar los resultados.
- Buscar instituciones y programas.
- Descargar los resultados en Excel.
- Descargar los resultados en CSV.

Las descargas deben respetar todos los filtros aplicados.

## 11. DISEÑO DE LA APLICACIÓN

Utilizar una identidad visual académica e institucional:

- Azul oscuro como color principal.
- Azul claro como color secundario.
- Fondo blanco o gris claro.
- Tarjetas KPI.
- Gráficos interactivos.
- Menú lateral organizado.
- Tipografía moderna y legible.

Organizar la aplicación en:

1. Inicio y resumen general.
2. Indicadores generales.
3. Evolución temporal.
4. Análisis por instituciones.
5. Análisis por programas académicos.
6. Análisis sociodemográfico.
7. Análisis geográfico.
8. Consulta y descarga de datos.

## 12. GENERACIÓN DEL HTML DEL NOTEBOOK

Generar una versión HTML del notebook:

analisis_egresados.html

Tomar como referencia de presentación el siguiente ejemplo:

https://briamtorres.github.io/CienciaDatosRepo/TallerGrupo6/taller_salud.html

Utilizar Jupyter nbconvert para convertir el notebook.

El HTML debe conservar:

- Títulos.
- Explicaciones.
- Tablas.
- Gráficos.
- Resultados estadísticos.
- Conclusiones.

Debe visualizarse directamente desde cualquier navegador sin requerir Python o Jupyter.

Guardar el archivo en la carpeta docs.

## 13. PUBLICACIÓN MEDIANTE GITHUB PAGES

Repositorio:

https://github.com/jaen121/Graduados_IES_2021_2015_Colombia

Configurar GitHub Pages para publicar el contenido de la carpeta docs de la rama main.

Crear un archivo docs/index.html que contenga:

- Nombre del proyecto.
- Descripción.
- Periodo de estudio.
- Enlace al análisis HTML.
- Enlace a la aplicación Streamlit.
- Enlace al repositorio GitHub.

El enlace previsto para el análisis será:

https://jaen121.github.io/Graduados_IES_2021_2015_Colombia/analisis_egresados.html

Verificar que la publicación esté activa antes de informar que el enlace funciona.

## 14. PUBLICACIÓN MEDIANTE STREAMLIT COMMUNITY CLOUD

Tomar como referencia:

https://grupo6estimadorconsulta.streamlit.app/

Publicar app.py mediante:

https://share.streamlit.io/

Configuración:

- Repositorio: jaen121/Graduados_IES_2021_2015_Colombia.
- Rama: main.
- Archivo principal: app.py.
- Dependencias: requirements.txt.

Nombre sugerido:

graduados-ies-colombia

URL prevista:

https://graduados-ies-colombia.streamlit.app/

Verificar la disponibilidad del nombre y el despliegue real.

La aplicación debe leer los archivos Excel utilizando rutas relativas del repositorio.

Comprobar que todos los componentes funcionen correctamente en la nube.

Si se requiere intervención manual del propietario de la cuenta, indicar los pasos exactos.

## 15. ESTRUCTURA DEL PROYECTO

Organizar el proyecto de la siguiente manera:

Graduados_IES_2021_2025_Colombia/

- Analisis_egresados_año.ipynb
- app.py
- data/
  - Estudiantes Graduados 2021.xlsx
  - Estudiantes Graduados 2022.xlsx
  - Estudiantes Graduados 2023.xlsx
  - Estudiantes Graduados 2024.xlsx
  - Estudiantes Graduados 2025.xlsx
- docs/
  - index.html
  - analisis_egresados.html
- requirements.txt
- README.md
- .gitignore

Se pueden crear módulos adicionales para organizar el código, siempre que se mantenga una estructura clara.

Si los archivos Excel ya se encuentran en la raíz del proyecto, adaptar las rutas y evitar duplicarlos innecesariamente.

## 16. DEPENDENCIAS

Crear requirements.txt con las librerías necesarias.

Incluir como mínimo:

pandas
numpy
openpyxl
streamlit
plotly
matplotlib
seaborn
jupyter
nbconvert
xlsxwriter

Verificar la compatibilidad de las dependencias.

## 17. DOCUMENTACIÓN

Crear un README.md en español que incluya:

- Descripción del proyecto.
- Objetivos.
- Fuentes de información.
- Periodo de estudio.
- Variables utilizadas.
- Tecnologías utilizadas.
- Estructura del repositorio.
- Instrucciones de instalación.
- Instrucciones de ejecución del notebook.
- Instrucciones para ejecutar Streamlit.
- Enlace al HTML.
- Enlace a la aplicación.
- Información de publicación.

Incluir los comandos:

pip install -r requirements.txt

streamlit run app.py

## 18. GITHUB Y CONTROL DE VERSIONES

Trabajar sobre el repositorio:

https://github.com/jaen121/Graduados_IES_2021_2015_Colombia

Utilizar la rama main.

Realizar:

1. Verificar la conexión con GitHub.
2. Revisar los cambios existentes.
3. Mantener los archivos originales.
4. Actualizar el notebook.
5. Crear app.py.
6. Crear requirements.txt.
7. Generar el HTML.
8. Crear o actualizar README.md.
9. Crear .gitignore.
10. Realizar commits descriptivos.
11. Subir los cambios al repositorio.

No sobrescribir cambios de otros colaboradores.

No publicar contraseñas, tokens ni credenciales.

Si no se dispone de permisos para subir cambios, preparar los archivos y proporcionar los comandos necesarios.

## 19. VALIDACIÓN Y PRUEBAS

Antes de finalizar:

### Datos
- Verificar la carga de los cinco archivos.
- Comprobar las columnas.
- Verificar los tipos de datos.
- Revisar duplicados y valores faltantes.
- Comprobar los totales de graduados.
- Verificar la integración de los años.

### Notebook
- Ejecutar todas las celdas.
- Verificar gráficos y tablas.
- Comprobar que no existan errores.
- Generar conclusiones sustentadas en los resultados.

### Streamlit
- Ejecutar localmente.
- Probar todos los filtros.
- Comprobar los filtros dependientes.
- Verificar indicadores.
- Verificar gráficos.
- Comprobar las tablas.
- Probar descargas Excel y CSV.

### Publicación
- Verificar GitHub Pages.
- Verificar Streamlit Community Cloud.
- Abrir ambos enlaces.
- Comprobar su accesibilidad pública.

## 20. ENTREGA FINAL

Al terminar, entregar un informe que contenga:

### Archivos desarrollados
Indicar los archivos creados y modificados.

### Resultados del análisis
Informar:

- Registros por año.
- Total de graduados por año.
- Total consolidado.
- Número de instituciones.
- Número de programas.
- Variables utilizadas.
- Problemas de calidad identificados.

### Funcionalidades
Describir los filtros, indicadores, gráficos y opciones de descarga.

### Enlaces públicos

1. Repositorio GitHub:
https://github.com/jaen121/Graduados_IES_2021_2015_Colombia

2. Análisis HTML:
Enlace generado mediante GitHub Pages.

3. Aplicación Streamlit:
Enlace generado mediante Streamlit Community Cloud.

Diferenciar claramente los recursos desarrollados, probados y publicados.

No presentar enlaces ficticios ni afirmar que los despliegues fueron exitosos sin verificarlos.

## 21. INSTRUCCIÓN FINAL

Desarrollar el proyecto completo de principio a fin.

Priorizar:

- Calidad y consistencia de los datos.
- Exactitud de los indicadores.
- Reproducibilidad del análisis.
- Diseño profesional.
- Facilidad de uso.
- Funcionamiento de los filtros.
- Calidad de las visualizaciones.
- Documentación.
- Publicación web.

No detenerse después de escribir el código. Ejecutar las pruebas, identificar errores, corregirlos y preparar los despliegues.

Si alguna tarea requiere autorización manual, explicar exactamente qué debe hacer el usuario y continuar con las demás actividades que sí puedan realizarse.