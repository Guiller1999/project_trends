import os
from datetime import datetime
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import serpapi
from dotenv import load_dotenv
from logger import logger
from config import DATA_FOLDER, FILENAME_PARQUET, COUNTRY

# -------------------------------
# Cargar variable de entorno
# -------------------------------
load_dotenv()
API_KEY = os.getenv("API_KEY")
if not API_KEY:
    raise ValueError("No se encontró la variable SERPAPI_KEY")

# Nos conectamos a SerpApi
client = serpapi.Client(api_key=API_KEY)

# Valido que la carpeta de datos exista
os.makedirs(DATA_FOLDER, exist_ok=True)

# Configuramos el logger
logging = logger

# -------------------------------
# Función para obtener tendencias actuales
# -------------------------------
def obtener_tendencias_actuales(geo: str) -> pd.DataFrame:
    try:
        logging.info("Consultando tendencias actuales vía SerpApi...")
        params = {
            "engine": "google_trends_trending_now",
            "geo": geo,
            "api_key": API_KEY
        }
        results = client.search(params)

        # Validamos que tengamos tendencias
        if "trending_searches" not in results or len(results["trending_searches"]) == 0:
            logging.warning("No se encontraron tendencias en la respuesta.")
            return pd.DataFrame()


        records = []
        for topic in results["trending_searches"]: # Recorremos las tendencias y obtenemos los datos
            records.append({
                "tema": topic.get("query"),
                "fecha_hora": datetime.fromtimestamp(topic.get("start_timestamp")),
                "volumen_busqueda": topic.get("search_volume"),
                "categoria": topic.get("categories")[0].get("name"),
                "pais": geo
            })

        df = pd.DataFrame(records)
        logging.info(f"Se obtuvieron {df.shape[0]} tendencias actuales.")
        return df

    except Exception as e:
        logging.error(f"Error al obtener tendencias actuales: {e}")
        return pd.DataFrame()

# -------------------------------
# Función para guardar datos
# -------------------------------
def guardar_datos(df: pd.DataFrame) -> None:
    if df.empty:
        logging.warning("No hay datos para guardar.")
        return
    try:
        df.to_parquet(os.path.join(DATA_FOLDER, FILENAME_PARQUET), index=False)
        logging.info("Datos guardados correctamente.")
    except Exception as e:
        logging.error(f"Error al guardar datos: {e}")

# -------------------------------
# Función para visualizar
# -------------------------------

# Gráfico de barras: volumen de búsqueda por tema
def graficar_volumen_por_tema(df: pd.DataFrame) -> None:
    if df.empty:
        logging.warning("No hay datos para graficar.")
        return

    plt.figure(figsize=(12, 6))
    # Ordenar los temas por volumen en orden descendente
    df_sorted = df.sort_values(by="volumen_busqueda", ascending=False)
    sns.barplot(data=df_sorted, x="volumen_busqueda", y="tema", palette="viridis")
    plt.title(f"Tendencias actuales en {df['pais'][0]} - Volumen de búsqueda")
    plt.xlabel("Volumen de búsqueda estimado")
    plt.ylabel("Tópico")
    plt.tight_layout()
    plt.show()

# Gráfico de barras por categoría
def graficar_por_categoria(df: pd.DataFrame) -> None:
    if df.empty:
        logging.warning("No hay datos para graficar.")
        return

    plt.figure(figsize=(10, 6))
    # Contar cuántos temas hay por categoría
    sns.countplot(data=df, y="categoria", palette="magma", order=df['categoria'].value_counts().index)
    plt.title(f"Cantidad de tendencias por categoría en {df['pais'][0]}")
    plt.xlabel("Cantidad de tendencias")
    plt.ylabel("Categoría")
    plt.tight_layout()
    plt.show()

# Gráfico temporal (si quieres ver tendencias por hora)
def graficar_tendencias_temporales(df: pd.DataFrame) -> None:
    if df.empty:
        logging.warning("No hay datos para graficar.")
        return

    plt.figure(figsize=(12, 6))
    # Ordenar por fecha
    df_sorted = df.sort_values("fecha_hora")
    sns.lineplot(data=df_sorted, x="fecha_hora", y="volumen_busqueda", hue="tema", marker="o")
    plt.title(f"Volumen de búsqueda de tendencias en el tiempo - {df['pais'][0]}")
    plt.xlabel("Fecha y hora")
    plt.ylabel("Volumen de búsqueda")
    plt.legend(title="Tendencias")

    # -----------------------
    # Formato del eje X
    # -----------------------
    ax = plt.gca() # Obtener el objeto de ejes
    # Formato de fecha + hora + minutos
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d-%m-%Y %H:%M"))

    plt.tight_layout() # Ajustar el layout
    plt.xticks(rotation=45)
    plt.show()