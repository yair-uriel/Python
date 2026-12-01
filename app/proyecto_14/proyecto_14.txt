Proyecto: Análisis Exploratorio y Visualización de Datos con Pandas y Matplotlib 📊
¡Bienvenido! Hoy entrarás en el terreno de la Ciencia de Datos y Analítica utilizando el ecosistema estándar de la industria: Jupyter Notebooks, Pandas y Matplotlib. Aprenderás a cargar un dataset real, auditar y limpiar datos sucios (valores nulos y duplicados), transformar tablas creando nuevas columnas calculadas, agrupar y ordenar métricas clave, y comunicar tus hallazgos mediante gráficos de barras y líneas.


El Escenario
Eres el analista de datos de una plataforma de comercio electrónico que vende tecnología y accesorios en Latinoamérica. La gerencia te ha entregado el registro de ventas del semestre (ventas_ecommerce.csv), pero los datos vienen con errores de captura: filas duplicadas, precios faltantes y fechas como texto. Tu misión es construir un flujo de análisis en un Jupyter Notebook (.ipynb) que limpie el dataset, calcule ingresos netos y márgenes de ganancia, identifique qué categorías generan más ingresos y visualice la evolución mensual de ventas.


Requisitos Técnicos del Proyecto


Entorno Jupyter Notebook: Organiza el proyecto en celdas independientes (.ipynb) combinando bloques explicativos en Markdown y bloques ejecutables en Python. (Nota: El código también incluye la generación automática del archivo ventas_ecommerce.csv en la Celda 1 para que puedas ejecutarlo inmediatamente sin depender de descargas externas).


Exploración inicial (Pandas): Carga el dataset con pd.read_csv() e inspecciona su estructura usando .head(), .info(), .describe() y .isnull().sum().


Limpieza de datos: Elimina filas duplicadas con .drop_duplicates(), rellena o descarta valores nulos con .fillna() / .dropna() y convierte la columna de fecha al formato temporal con pd.to_datetime().


Transformación y creación de columnas: Crea una columna ingreso_total (cantidad * precio_unitario) y una columna mes extraída de la fecha (df["fecha"].dt.to_period("M")).


Conteo, ordenamiento y agrupación:


Cuenta transacciones por país usando .value_counts().


Agrupa los ingresos por categoría con .groupby("categoria")["ingreso_total"].sum() y ordénalos de mayor a menor con .sort_values(ascending=False).


Visualización (Matplotlib): Genera dos gráficos claros con títulos, etiquetas en los ejes y cuadrícula:


Un gráfico de barras (plt.bar) comparando los ingresos totales por categoría.


Un gráfico de líneas (plt.plot) mostrando la tendencia de ingresos mensuales.


Código Comentado Celda por Celda (Para Jupyter Notebook)


(Instala previamente las librerías si no las tienes: python -m pip install pandas matplotlib notebook)


Ejecutar: python -m notebook


Celda 1: Carga de Test.csv y Exploración Inicial
Python
import pandas as pd
import matplotlib.pyplot as plt


# 1. Cargamos Test.csv especificando el separador ';' y la codificación 'cp850' para leer tildes y '¿' correctamente
df = pd.read_csv("Test.csv", sep=";", encoding="cp850")


# 2. Exploramos dimensiones, primeras filas, tipos de datos y valores nulos
print(f"Dimensiones del dataset: {df.shape[0]} filas x {df.shape[1]} columnas")
display(df.head())


print("\n--- TIPOS DE DATOS Y VALORES NULOS ---")
df.info()
print("\nNulos por columna:\n", df.isnull().sum())


Celda 2: Limpieza, Renombrado de Columnas y Creación de Nuevas Variables
Python
# 1. Renombramos las 11 preguntas originales a nombres cortos y limpios para facilitar el análisis
df.columns = [
    "fecha",
    "genero",
    "rango_edad",
    "nivel_estudios",
    "ocupacion",
    "horas_celular",
    "revision_al_levantarse",
    "frecuencia_distraccion",
    "disminucion_concentracion",
    "distraccion_si_no",
    "capacidad_si_no"
]


# 2. Eliminamos espacios en blanco sobrantes en todos los textos y corregimos el error tipográfico 'Ocacionalmente'
for col in df.select_dtypes(include="object").columns:
    df[col] = df[col].str.strip()


df["frecuencia_distraccion"] = df["frecuencia_distraccion"].replace({
    "Ocacionalmente": "Ocasionalmente"
})


# 3. Convertimos 'fecha' a formato datetime (día/mes/año)
df["fecha"] = pd.to_datetime(df["fecha"], format="%d/%m/%Y")


# 4. CREAR COLUMNAS NUEVAS:
# a) Convertimos las horas de uso en un puntaje numérico estimado para poder promediar y graficar tendencias
mapa_horas = {
    "Menos de 2 horas": 1.0,
    "De 2 a 4 horas": 3.0,
    "De 4 a 6 horas": 5.0,
    "De 6 a 8 horas": 7.0,
    "Más de 8 horas": 9.0
}
df["horas_estimadas"] = df["horas_celular"].map(mapa_horas)


# b) Creamos una columna booleana/categórica que indica si la persona reportó pérdida de concentración (leve o notable)
df["afectacion_concentracion"] = df["disminucion_concentracion"].apply(
    lambda x: "Sí presenta afectación" if x.startswith("Sí") else "No / No seguro"
)


print("✅ Limpieza y creación de columnas completadas.")
display(df[["fecha", "genero", "rango_edad", "horas_celular", "horas_estimadas", "afectacion_concentracion"]].head())


Celda 3: Conteo, Agrupación y Ordenamiento de Resultados
Python
# 1. CONTAR Y ORDENAR LÓGICAMENTE: Distribución de horas diarias en el celular
orden_horas = [
    "Menos de 2 horas",
    "De 2 a 4 horas",
    "De 4 a 6 horas",
    "De 6 a 8 horas",
    "Más de 8 horas"
]
conteo_horas = df["horas_celular"].value_counts().reindex(orden_horas)
porcentaje_horas = (conteo_horas / len(df) * 100).round(1)


tabla_horas = pd.DataFrame({
    "Encuestados": conteo_horas,
    "Porcentaje (%)": porcentaje_horas
})
print("--- DISTRIBUCIÓN DE HORAS DIARIAS EN EL CELULAR ---")
display(tabla_horas)


# 2. AGRUPAR Y ORDENAR: Promedio de horas estimadas por rango de edad (ordenado de mayor a menor)
horas_por_edad = (
    df.groupby("rango_edad")["horas_estimadas"]
    .agg(Encuestados="count", Promedio_Horas="mean")
    .round(2)
    .sort_values(by="Promedio_Horas", ascending=False)
)
print("\n--- PROMEDIO DE HORAS DIARIAS POR RANGO DE EDAD ---")
display(horas_por_edad)


# 3. AGRUPAR POR FECHA: Cantidad de encuestas recibidas cada día (para el gráfico de líneas)
encuestas_por_dia = df.groupby("fecha").size().sort_index()
print("\n--- ENCUESTAS REGISTRADAS POR FECHA ---")
print(encuestas_por_dia)


# 4. TABLA CRUZADA: Afectación de concentración según horas de uso diario
print("\n--- AFECTACIÓN EN LA CONCENTRACIÓN VS. HORAS DE USO ---")
display(pd.crosstab(df["horas_celular"], df["afectacion_concentracion"]).reindex(orden_horas))


Celda 4: Visualización con Matplotlib (Gráfico de Barras y Gráfico de Líneas)
Python
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(15, 5.5))


# --- GRÁFICO 1: BARRAS (Horas diarias frente al celular) ---
colores = ["#4caf50", "#2196f3", "#ffb300", "#f57c00", "#d32f2f"]
barras = axes[0].bar(
    tabla_horas.index,
    tabla_horas["Encuestados"],
    color=colores,
    edgecolor="black"
)
axes[0].set_title("Tiempo Diario de Uso del Celular (n = 66)", fontsize=13, fontweight="bold")
axes[0].set_ylabel("Cantidad de Encuestados", fontsize=11)
axes[0].set_ylim(0, max(tabla_horas["Encuestados"]) + 5)
axes[0].tick_params(axis="x", rotation=20)
axes[0].grid(axis="y", linestyle="--", alpha=0.5)


# Etiquetas con frecuencia y porcentaje encima de cada barra
for barra, pct in zip(barras, tabla_horas["Porcentaje (%)"]):
    altura = barra.get_height()
    axes[0].text(
        barra.get_x() + barra.get_width() / 2,
        altura + 0.6,
        f"{int(altura)}\n({pct}%)",
        ha="center",
        fontsize=9.5,
        fontweight="bold"
    )


# --- GRÁFICO 2: LÍNEAS (Evolución de respuestas recibidas por fecha) ---
fechas_str = encuestas_por_dia.index.strftime("%d/%m")
axes[1].plot(
    fechas_str,
    encuestas_por_dia.values,
    marker="o",
    color="#1565c0",
    linewidth=2.5,
    markersize=8
)
axes[1].set_title("Respuestas Recibidas por Día (Noviembre 2026)", fontsize=13, fontweight="bold")
axes[1].set_xlabel("Fecha de respuesta", fontsize=11)
axes[1].set_ylabel("Cantidad de encuestas", fontsize=11)
axes[1].set_ylim(0, max(encuestas_por_dia.values) + 5)
axes[1].grid(True, linestyle="--", alpha=0.5)


for i, valor in enumerate(encuestas_por_dia.values):
    axes[1].text(i, valor + 0.8, str(valor), ha="center", fontweight="bold")


plt.tight_layout()
plt.savefig("analisis_encuesta_celular.png", dpi=150)
plt.show()