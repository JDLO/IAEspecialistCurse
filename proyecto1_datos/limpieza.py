"""
limpieza.py · Limpiar los datos
================================

Los datos de verdad casi nunca vienen perfectos. Nuestro CSV tiene:
    - 100 filas repetidas
    - números escritos con coma (12,5) en vez de punto (12.5)
    - textos que significan "no hay dato": 'n/d' y '--'
    - celdas vacías
    - todas las columnas leídas como texto

La limpieza se hace en 5 PASOS, y el programa explica cada uno:
    Paso 1. Quitar las filas repetidas
    Paso 2. Convertir los textos en números
    Paso 3. Rellenar los huecos con la mediana
    Paso 4. Convertir la estación (texto) en un número
    Paso 5. Sacar el mes de la fecha

IMPORTANTE: nunca modificamos el CSV original. Trabajamos con una copia.
"""

import pandas as pd

COLUMNAS_NUMERICAS = ["hora", "temperatura", "viento", "lluvia", "NO2", "PM10", "O3"]


def limpiar(datos):
    # .copy() → hacemos una copia para no estropear la tabla original
    datos = datos.copy()
    filas_al_principio = len(datos)

    print("\n" + "=" * 50)
    print("  LIMPIEZA DE LOS DATOS")
    print("=" * 50)

    # ------------------------------------------------------------------
    # PASO 1. Quitar las filas repetidas
    # Una fila repetida cuenta dos veces lo mismo y engaña a los modelos.
    # ------------------------------------------------------------------
    repetidas = datos.duplicated().sum()
    datos = datos.drop_duplicates()
    print(f"\nPaso 1. Quito {repetidas} filas repetidas.")

    # ------------------------------------------------------------------
    # PASO 2. Convertir los textos en números
    #   a) Cambiamos la coma por un punto:   "12,5" → "12.5"
    #   b) pd.to_numeric convierte el texto en número.
    #      errors="coerce" significa: si no puedes ('n/d', '--', ''),
    #      pon NaN ("Not a Number" = dato que falta).
    # ------------------------------------------------------------------
    print("\nPaso 2. Convierto los textos en números:")
    for columna in COLUMNAS_NUMERICAS:
        texto = datos[columna].astype(str).str.replace(",", ".", regex=False)
        datos[columna] = pd.to_numeric(texto, errors="coerce")
        print(f"   {columna:<12} → ahora es número. Datos que faltan: {datos[columna].isna().sum()}")

    # ------------------------------------------------------------------
    # PASO 3. Rellenar los huecos con la mediana
    # ¿Por qué la MEDIANA y no la media? Porque la mediana (el valor del medio)
    # no se deja engañar por unos pocos valores muy altos.
    # Otra opción sería borrar esas filas, pero perderíamos información.
    # ------------------------------------------------------------------
    print("\nPaso 3. Relleno los huecos con la mediana de cada columna:")
    for columna in COLUMNAS_NUMERICAS:
        huecos = datos[columna].isna().sum()
        if huecos > 0:
            mediana = datos[columna].median()
            datos[columna] = datos[columna].fillna(mediana)
            print(f"   {columna:<12} {huecos} huecos rellenados con {mediana}")

    # ------------------------------------------------------------------
    # PASO 4. Convertir la estación en un número
    # Los modelos de Machine Learning solo entienden números.
    # Ordenamos los nombres alfabéticamente y les damos 0, 1, 2...
    # Guardamos el texto original en 'estacion' y el número en 'estacion_num'.
    # ------------------------------------------------------------------
    print("\nPaso 4. Convierto la estación en un número (columna 'estacion_num'):")
    nombres = sorted(datos["estacion"].unique())           # lista ordenada sin repetidos
    codigos = {nombre: numero for numero, nombre in enumerate(nombres)}
    datos["estacion_num"] = datos["estacion"].map(codigos)
    for nombre, numero in codigos.items():
        print(f"   {numero} = {nombre}")

    # ------------------------------------------------------------------
    # PASO 5. Sacar el mes de la fecha
    # La fecha completa (15/03/2024) no le sirve mucho a un modelo,
    # pero el MES sí: en verano hace más calor y hay más ozono.
    # ------------------------------------------------------------------
    fechas = pd.to_datetime(datos["fecha"], format="%d/%m/%Y")
    datos["mes"] = fechas.dt.month
    print("\nPaso 5. Saco el mes de la fecha (columna 'mes', de 1 a 12).")

    # Ordenamos las columnas para que la tabla quede más clara
    orden = ["fecha", "mes", "hora", "estacion", "estacion_num",
             "temperatura", "viento", "lluvia", "NO2", "PM10", "O3", "calidad"]
    datos = datos[orden].reset_index(drop=True)

    print(f"\n✅ Limpieza terminada: de {filas_al_principio} filas pasamos a {len(datos)}.")
    print("   Usa la opción 2 para ver cómo han cambiado los datos.")
    return datos
