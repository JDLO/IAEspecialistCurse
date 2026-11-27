# =====================================================
#  CARGA: leer el archivo CSV y convertirlo en una tabla
# =====================================================
import pandas as pd

RUTA_POR_DEFECTO = "datos/calidad_aire_gijon.csv"


def cargar_csv():
    ruta = input(f"Ruta del CSV (Enter = {RUTA_POR_DEFECTO}): ")
    if ruta == "":
        ruta = RUTA_POR_DEFECTO

    try:
        # sep=";" porque en este CSV las columnas van separadas por punto y coma
        datos = pd.read_csv(ruta, sep=";")
    except FileNotFoundError:
        print("No encuentro el archivo. Revisa la ruta.")
        return None

    print(f"CSV cargado: {datos.shape[0]} filas y {datos.shape[1]} columnas.")
    return datos
