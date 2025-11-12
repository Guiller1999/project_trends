import google_trends as gt
from config import COUNTRY


if __name__ == "__main__":
    df_trends = gt.obtener_tendencias_actuales(COUNTRY)
    gt.guardar_datos(df_trends)
    gt.graficar_volumen_por_tema(df_trends)
    gt.graficar_por_categoria(df_trends)
    gt.graficar_tendencias_temporales(df_trends)