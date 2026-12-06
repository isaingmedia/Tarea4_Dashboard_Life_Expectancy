# Esperanza de vida: desarrollo y escolaridad | Life Expectancy (WHO)

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://isaingmedia-life-expectancy-who-tarea4.streamlit.app/)

## Descripción del proyecto

Este proyecto tiene como propósito comunicar los resultados del análisis exploratorio de datos desarrollado en la Tarea 3, mediante un dashboard interactivo construido con Python y Streamlit. La aplicación permite explorar la esperanza de vida de los países según su nivel de desarrollo, los años de escolaridad y su evolución durante el periodo 2000–2015.

Para el desarrollo del análisis se utilizó el conjunto de datos Life Expectancy (WHO), disponible en Kaggle, el cual contiene 2.938 registros, 22 variables e información de 193 países. El dataset reúne indicadores relacionados con la salud, la educación, la economía y las condiciones de desarrollo de los países.

La elección de este conjunto de datos responde a la importancia de comprender las diferencias en la esperanza de vida y su relación con las condiciones de bienestar de la población. El dashboard facilita la exploración de los datos y la comunicación de los principales hallazgos a una audiencia no técnica, mediante filtros interactivos, indicadores estadísticos, visualizaciones y una narrativa analítica.

## Vista del dashboard

![Dashboard interactivo de esperanza de vida](images/dashboard.png)

*Figura 1. Vista del dashboard interactivo con todos los países y el periodo completo de análisis (2000–2015). Fuente: elaboración propia.*

## Evidencias de desarrollo y funcionamiento

Durante el desarrollo del dashboard se realizaron diferentes pruebas para verificar la actualización de las métricas, las visualizaciones, los filtros interactivos, la validación estadística y la coherencia de la narrativa analítica.

### Componente 1 — Estructura mínima del dashboard

| Evidencia | Descripción | Documento |
|---|---|---|
| Ejecución inicial | Dashboard con todos los países durante el periodo 2000–2015. | [Consultar PDF](evidencias/Componente1_Todos.pdf) |
| Filtro categórico | Verificación del funcionamiento del filtro por nivel de desarrollo. | [Consultar PDF](evidencias/Componente1_Desarrollados.pdf) |
| Filtro numérico | Verificación de la actualización de los resultados para el periodo 2010–2015. | [Consultar PDF](evidencias/Componente1_2010_2015.pdf) |

### Componente 2 — Narrativa analítica para audiencia no técnica

| Evidencia | Descripción | Documento |
|---|---|---|
| Implementación de la narrativa | Dashboard con las cuatro preguntas de la narrativa y las tres visualizaciones de apoyo. | [Consultar PDF](evidencias/Componente2_Todos.pdf) |
| Verificación de funcionamiento | Comprobación de la actualización de los resultados exploratorios y la conservación de los hallazgos originales al aplicar los filtros. | [Consultar PDF](evidencias/Componente2_2010_2015.pdf) |

Las evidencias corresponden a las pruebas realizadas durante la ejecución local de la aplicación en Streamlit.

## Dashboard publicado

El dashboard interactivo se encuentra disponible públicamente en Streamlit Community Cloud. La aplicación permite explorar los datos, utilizar los filtros interactivos, consultar las visualizaciones y comprender los principales hallazgos del análisis de la esperanza de vida.

[Acceder al dashboard interactivo — Life Expectancy (WHO)](https://isaingmedia-life-expectancy-who-tarea4.streamlit.app/)

## Hallazgos principales del análisis exploratorio de datos

- Los países desarrollados presentan una esperanza de vida promedio de 79,20 años, mientras que los países en desarrollo registran un promedio de 67,11 años, con una diferencia de 12,09 años.
- Los países con mayores años de escolaridad suelen presentar una mayor esperanza de vida. Esta relación no implica necesariamente causalidad.
- La esperanza de vida promedio aumentó aproximadamente de 66,8 años en 2000 a 71,6 años en 2015, evidenciando una evolución favorable durante el periodo analizado.

## Estructura del proyecto

- `app.py`: código principal del dashboard interactivo.
- `Life Expectancy Data.csv`: conjunto de datos utilizado en el análisis.
- `requirements.txt`: librerías necesarias para ejecutar la aplicación.
- `README.md`: documentación y presentación del proyecto.
- `images/`: carpeta que contiene la captura de pantalla del dashboard.
- `evidencias/`: carpeta que contiene los documentos PDF de las pruebas de funcionamiento de los componentes 1 y 2.

## Instrucciones de instalación y ejecución local

### Paso 1. Descargar el repositorio

Descargar el repositorio desde GitHub mediante la opción Code > Download ZIP y extraer los archivos en una carpeta del computador.

### Paso 2. Verificar la instalación de Python

Abrir una terminal y ejecutar:

```bash
python --version
```

### Paso 3. Abrir la carpeta del proyecto

Abrir la carpeta descargada en Visual Studio Code y seleccionar Terminal > New Terminal.

### Paso 4. Instalar las dependencias

Ejecutar el siguiente comando:

```bash
python -m pip install -r requirements.txt
```

### Paso 5. Ejecutar el dashboard

Ejecutar:

```bash
python -m streamlit run app.py
```

### Paso 6. Visualizar la aplicación

Abrir el navegador e ingresar a:

http://localhost:8501

## Tecnologías utilizadas

- Python
- Streamlit
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Fuente de los datos

Para el desarrollo de este proyecto se utilizó el Dataset E: Life Expectancy (WHO), seleccionado en la Tarea 3 del curso Programación para el análisis de datos.

- **Nombre del dataset:** Life Expectancy (WHO).
- **Fuente:** Organización Mundial de la Salud (OMS) / Kaggle.
- **Enlace de acceso:** [Life Expectancy (WHO) — Kaggle](https://www.kaggle.com/datasets/kumarajarshi/life-expectancy-who).
- **Temáticas:** Salud pública, economía del desarrollo y ciencias sociales.
- **Cantidad de registros:** 2.938.
- **Cantidad de variables:** 22.
- **Cobertura:** 193 países.
- **Periodo de análisis:** 2000–2015.
- **Georreferenciación:** No.
- **Variación temporal:** Sí.

## Información académica

- **Estudiante:** Laura Isabella Moreno Herrera
- **Grupo:** 48
- **Curso:** Programación para el análisis de datos
- **Programa:** Especialización en Ciencia de Datos y Analítica
- **Universidad:** Universidad Nacional Abierta y a Distancia (UNAD)
- **Actividad:** Tarea 4 — Comunicación de resultados mediante dashboard interactivo
- **Fecha:** Diciembre de 2026
