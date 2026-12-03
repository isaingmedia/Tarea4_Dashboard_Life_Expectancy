# Tarea 4 - Comunicación de resultados mediante dashboard interactivo
# Componente 1: estructura del dashboard
from pathlib import Path
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_ind
from math import isfinite

# 1. Configuración y título
st.set_page_config(page_title='Life Expectancy (WHO)', layout='wide')
st.title('Esperanza de vida: desarrollo y escolaridad | Life Expectancy (WHO)')
st.caption('UNAD · Tarea 4 · Análisis de datos de 2000 a 2015')

# 2. Carga de datos
ruta = Path(__file__).parent / 'Life Expectancy Data.csv'
if not ruta.exists():
    st.error('El archivo Life Expectancy Data.csv debe estar junto a app.py.')
    st.stop()
df = pd.read_csv(ruta)
df.columns = df.columns.str.strip()

# 3. Sidebar: filtros categórico y numérico
st.sidebar.header('Filtros interactivos')
status = st.sidebar.selectbox('Nivel de desarrollo', ['Todos', 'Developed', 'Developing'],
    format_func=lambda x: {'Developed': 'Desarrollados', 'Developing': 'En desarrollo'}.get(x, x))
# Se usa el año para no seleccionar por la propia variable de la prueba t.
minimo = int(df['Year'].min())
maximo = int(df['Year'].max())
inicio, fin = st.sidebar.slider('Periodo de análisis', minimo, maximo, (minimo, maximo))
dff = df[df['Year'].between(inicio, fin)].copy()
if status != 'Todos':
    dff = dff[dff['Status'] == status].copy()
if dff.empty:
    st.warning('No hay registros para los filtros seleccionados.')
    st.stop()

# 4. Exploración de datos
st.header('1. Exploración de datos')
serie = dff['Life expectancy'].dropna()
col1, col2, col3 = st.columns(3)
col1.metric('Media (años)', f'{serie.mean():.2f}' if not serie.empty else 'No disponible')
col2.metric('Desviación estándar (años)', f'{serie.std():.2f}' if len(serie) > 1 else 'No disponible')
col3.metric('Conteo de registros', len(dff))
st.caption(f'{len(serie)} registros tienen esperanza de vida disponible. Cada fila representa un país en un año.')
st.dataframe(dff, hide_index=True)

# 5. Visualizaciones de la Tarea 3, Parte 3
st.header('2. Visualizaciones')
sns.set_theme(style='whitegrid')
fig, ax = plt.subplots(figsize=(8, 5))
sns.countplot(data=dff, x='Status', hue='Status', ax=ax)
ax.set(title='Frecuencia de observaciones según el nivel de desarrollo', xlabel='Nivel de desarrollo', ylabel='Cantidad de observaciones')
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)
st.caption('Muestra cuántos registros corresponden a cada nivel de desarrollo.')

fig, ax = plt.subplots(figsize=(8, 5))
sns.scatterplot(data=dff, x='Schooling', y='Life expectancy', alpha=0.5, ax=ax)
ax.set(title='Relación entre escolaridad y esperanza de vida', xlabel='Escolaridad (años)', ylabel='Esperanza de vida (años)')
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)
st.caption('Permite observar si una mayor escolaridad suele acompañarse de una mayor esperanza de vida.')

tendencia = dff.groupby('Year', as_index=False)['Life expectancy'].mean()
fig, ax = plt.subplots(figsize=(10, 5))
sns.lineplot(data=tendencia, x='Year', y='Life expectancy', marker='o', ax=ax)
ax.set(title='Evolución de la esperanza de vida promedio', xlabel='Año', ylabel='Esperanza de vida promedio (años)')
ax.set_xticks(tendencia['Year'])
ax.tick_params(axis='x', rotation=45)
fig.tight_layout()
st.pyplot(fig)
plt.close(fig)
st.caption('Muestra el promedio de los registros disponibles por año, sin ponderar por población.')

# 6. Validación estadística de la Tarea 3, Parte 1
st.header('3. Validación estadística')
st.write('Se compara la esperanza de vida promedio de los dos niveles de desarrollo.')
grupo_desarrollados = dff.loc[dff['Status'] == 'Developed', 'Life expectancy'].dropna()
grupo_en_desarrollo = dff.loc[dff['Status'] == 'Developing', 'Life expectancy'].dropna()
if min(len(grupo_desarrollados), len(grupo_en_desarrollo)) < 2:
    st.info('Selecciona Todos y un periodo con al menos dos datos válidos por grupo para realizar la comparación.')
else:
    estadistico_t, p_value = ttest_ind(grupo_desarrollados, grupo_en_desarrollo, equal_var=False)
    st.write(f'Promedio de países desarrollados: {grupo_desarrollados.mean():.2f} años.')
    st.write(f'Promedio de países en desarrollo: {grupo_en_desarrollo.mean():.2f} años.')
    if not (isfinite(estadistico_t) and isfinite(p_value)):
        st.info('No se obtuvo un resultado estadístico interpretable.')
    elif p_value < 0.05:
        st.write('La comparación aporta evidencia de una diferencia entre los promedios de ambos grupos, bajo los supuestos de la prueba.')
    else:
        st.write('La comparación no aporta evidencia suficiente para afirmar que los promedios sean diferentes.')
    with st.expander('Detalles de la prueba t de Welch'):
        st.write(f'Estadístico t: {estadistico_t:.4f}')
        st.write(f'Valor p: {p_value:.3e}')
        st.write('Nivel de significancia: 0,05.')
st.caption('Un mismo país aparece en varios años; por ello, las observaciones pueden no ser independientes. La comparación es exploratoria y no demuestra causalidad.')

# Componente 2: narrativa analítica para audiencia no técnica

# 7. Hallazgos - Componente 2: narrativa analítica para audiencia no técnica
st.header('4. Hallazgos')

st.caption(
    'Los siguientes hallazgos y gráficos corresponden al análisis '
    'original completo (2000–2015) y son independientes de los filtros activos.'
)

# 7.1. Narrativa analítica
st.markdown('''
### ¿Qué analicé?

Analicé la esperanza de vida de 193 países durante el periodo 
comprendido entre 2000 y 2015, utilizando el conjunto de datos 
Life Expectancy (WHO). Este contiene 2.938 registros que reúnen 
información sobre las condiciones de salud, educación, economía 
y nivel de desarrollo de los países. El propósito del análisis 
fue identificar diferencias en la esperanza de vida y reconocer 
factores que podrían estar relacionados con el bienestar de la 
población.

### ¿Qué encontré?

Los resultados muestran que los países desarrollados presentan 
una esperanza de vida promedio de 79,20 años, mientras que en 
los países en desarrollo es de 67,11 años, lo que representa una 
diferencia de 12,09 años. Asimismo, observé que los países con 
mayores años de escolaridad suelen presentar una mayor esperanza 
de vida. Por otra parte, el promedio de esperanza de vida aumentó 
aproximadamente de 66,8 años en 2000 a 71,6 años en 2015.

### ¿Qué significa?

Estos hallazgos permiten reconocer que existen diferencias 
importantes en las condiciones de vida entre los países. La 
relación entre escolaridad y esperanza de vida sugiere que la 
educación es un aspecto relevante al estudiar el bienestar de 
la población. Además, el aumento observado durante el periodo 
analizado refleja una evolución favorable de la esperanza de 
vida promedio. Sin embargo, estos resultados no permiten afirmar 
que la educación o el nivel de desarrollo sean por sí solos las 
causas directas de una mayor esperanza de vida.

### ¿Qué se recomendaría?

A partir de los resultados, recomendaría priorizar el seguimiento 
de los indicadores de salud y educación en los países con menor 
esperanza de vida, especialmente en aquellos en desarrollo. 
También sería pertinente evaluar estrategias orientadas al acceso 
a la educación, la prevención de enfermedades y la atención en 
salud, para determinar su contribución al bienestar de la población. 
Finalmente, sugiero realizar un seguimiento periódico de estos 
indicadores para identificar avances, reconocer desigualdades 
persistentes y orientar la toma de decisiones hacia el mejoramiento 
de las condiciones de vida de la población.
''')

# 7.2. Visualizaciones de apoyo a los hallazgos
st.subheader('Visualizaciones de apoyo a los hallazgos')

# Gráfico 1: esperanza de vida promedio por nivel de desarrollo
promedios = df.groupby('Status')['Life expectancy'].mean()
promedios = promedios.reindex(['Developed', 'Developing'])
promedios = promedios.rename(index={
    'Developed': 'Países desarrollados',
    'Developing': 'Países en desarrollo'
})

fig, ax = plt.subplots(figsize=(8, 5))

barras = ax.bar(
    promedios.index,
    promedios.values,
    color=['#4c72b0', '#dd8452']
)

ax.bar_label(barras, fmt='%.2f', padding=3)
ax.set(
    title='¿En qué grupo de países se vive más tiempo?',
    xlabel='Nivel de desarrollo',
    ylabel='Esperanza de vida promedio (años)'
)
ax.set_ylim(0, 90)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.caption(
    'Los países desarrollados presentan una esperanza de vida '
    'promedio aproximadamente 12 años mayor que los países '
    'en desarrollo.'
)

# Gráfico 2: escolaridad y esperanza de vida
fig, ax = plt.subplots(figsize=(8, 5))

sns.scatterplot(
    data=df,
    x='Schooling',
    y='Life expectancy',
    alpha=0.5,
    color='#4c72b0',
    ax=ax
)

ax.set(
    title='¿Cómo se relaciona la escolaridad con la esperanza de vida?',
    xlabel='Años de escolaridad',
    ylabel='Esperanza de vida (años)'
)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.caption(
    'Una mayor cantidad de años de escolaridad suele acompañarse '
    'de una mayor esperanza de vida. Esta relación no demuestra '
    'que la educación sea su causa directa.'
)

# Gráfico 3: evolución de la esperanza de vida
tendencia_general = df.groupby(
    'Year', as_index=False
)['Life expectancy'].mean()

fig, ax = plt.subplots(figsize=(10, 5))

sns.lineplot(
    data=tendencia_general,
    x='Year',
    y='Life expectancy',
    marker='o',
    color='#4c72b0',
    ax=ax
)

ax.set(
    title='¿Cómo ha cambiado la esperanza de vida entre 2000 y 2015?',
    xlabel='Año',
    ylabel='Esperanza de vida promedio (años)'
)

ax.set_xticks(tendencia_general['Year'])
ax.tick_params(axis='x', rotation=45)

fig.tight_layout()
st.pyplot(fig)
plt.close(fig)

st.caption(
    'La esperanza de vida promedio aumentó aproximadamente '
    '4,8 años durante el periodo analizado. Los promedios '
    'corresponden a los registros disponibles y no están '
    'ponderados por población.'
)

st.caption(
    'Fuente: elaboración propia a partir del análisis de la '
    'Tarea 3 y del conjunto de datos Life Expectancy (WHO).'
)