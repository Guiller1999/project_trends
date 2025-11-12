from datetime import datetime

# -------------------------------
# Configuración
# -------------------------------
DATA_FOLDER = "data"
COUNTRY = "EC"  # Ecuador
TIMESTAMP = datetime.now().strftime("%Y%m%d_%H%M%S")
FILENAME_PARQUET = f"trends_now_{COUNTRY}_{TIMESTAMP}.parquet"