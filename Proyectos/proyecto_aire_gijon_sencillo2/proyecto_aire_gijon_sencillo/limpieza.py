# =====================================================
#  LIMPIEZA: dejar los datos listos para trabajar
# =====================================================
import pandas as pd


def limpiar(datos):
    datos = datos.copy()   # trabajamos con una copia para no estropear el original
    print()
    print(f"Filas al empezar: {len(datos)}")

    # PASO 1: quitar filas repetidas
    datos = datos.drop_duplicates()
    print(f"1. Quito filas repetidas -> quedan {len(datos)} filas")

    # PASO 2: convertir a números las columnas que son números
    # En el CSV los decimales vienen con coma (12,5) y hay textos como "n/d" o "--".
    # Cambiamos la coma por un punto y lo que no sea un número se queda vacío (NaN).
    for columna in datos.columns:
        convertida = pd.to_numeric(datos[columna].astype(str).str.replace(",", "."), errors="coerce")
        # Si más de la mitad de la columna son números, nos quedamos con la versión numérica
        if convertida.notna().mean() > 0.5:
            datos[columna] = convertida
    print("2. Paso a números las columnas numéricas (coma -> punto, 'n/d' -> vacío)")

    # PASO 3: de la fecha sacamos el mes (1 a 12) y quitamos la fecha
    if "fecha" in datos.columns:
        datos["mes"] = pd.to_datetime(datos["fecha"], dayfirst=True).dt.month
        datos = datos.drop(columns="fecha")
        print("3. Saco el mes de la fecha y quito la columna fecha")

    # PASO 4: los modelos solo usan números, así que damos un número a cada estación
    if "estacion" in datos.columns:
        datos["estacion_num"] = datos["estacion"].astype("category").cat.codes
        print("4. Creo la columna estacion_num (un número para cada estación):")
        for nombre, numero in datos.groupby("estacion")["estacion_num"].first().items():
            print(f"   - {numero} = {nombre}")

    # PASO 5: rellenar los vacíos con la mediana de su columna
    print("5. Relleno los vacíos con la mediana de cada columna:")
    for columna in datos.select_dtypes("number").columns:
        vacios = datos[columna].isna().sum()
        if vacios > 0:
            datos[columna] = datos[columna].fillna(datos[columna].median())
            print(f"   - {columna}: {vacios} vacíos rellenados")

    print(f"Limpieza terminada: {len(datos)} filas y {datos.shape[1]} columnas.")
    return datos
