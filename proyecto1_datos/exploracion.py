"""
exploracion.py · Describir los datos
=====================================

Antes de hacer nada con unos datos hay que MIRARLOS. Aquí respondemos a:
    1. ¿Cuántas filas y columnas hay?
    2. ¿De qué tipo es cada columna? (número o texto)
    3. ¿Hay celdas vacías o raras?
    4. ¿Hay filas repetidas?
    5. Si ya hay números: ¿cuál es la media, el mínimo, el máximo...?

Esta opción conviene usarla DOS veces: antes de limpiar y después de limpiar,
para comparar.
"""

import pandas as pd
from graficos import pedir_columna

# Textos que en nuestro CSV significan "no hay dato"
VALORES_RAROS = ["", "n/d", "--"]
VALORES_SI = ["si", "s", "y", "yes"]

def describir(datos):
    print("\n" + "=" * 50)
    print("  DESCRIPCIÓN DE LOS DATOS")
    print("=" * 50)

    # 1. Tamaño
    filas, columnas = datos.shape
    print(f"\n1) Tamaño: {filas} filas y {columnas} columnas.")

    # 2. Tipo de cada columna
    #    - object / str  → texto
    #    - int64         → número entero (1, 2, 3)
    #    - float64       → número con decimales (2.5)
    print("\n2) Tipo de cada columna:")
    for columna in datos.columns:
        tipo = datos[columna].dtype
        nombre_tipo = "número" if pd.api.types.is_numeric_dtype(tipo) else "texto"
        print(f"   {columna:<15} {str(tipo):<10} ({nombre_tipo})")

    # 3. Celdas vacías o raras en cada columna
    print("\n3) Celdas vacías o raras ('', 'n/d', '--' o vacío de verdad):")
    hay_problemas = False
    for columna in datos.columns:
        # .isna() → True donde la celda está vacía "de verdad" (NaN)
        # .isin(lista) → True donde la celda es uno de los textos raros
        malas = datos[columna].isna() | datos[columna].isin(VALORES_RAROS)
        cuantas = malas.sum()          # True cuenta como 1, False como 0
        if cuantas > 0:
            hay_problemas = True
            print(f"   {columna:<15} {cuantas} celdas")
    if not hay_problemas:
        print("   Ninguna. ¡Perfecto!")

    # Comas decimales: "12,5" en vez de "12.5". Python solo entiende el punto.
    if not pd.api.types.is_numeric_dtype(datos["NO2"]):
        con_coma = datos["NO2"].astype(str).str.contains(",").sum()
        print(f"\n   Además, en NO2 hay {con_coma} números escritos con coma (12,5).")
        print("   Python no los entiende como números: necesita el punto (12.5).")

    # 4. Filas repetidas
    repetidas = datos.duplicated().sum()
    print(f"\n4) Filas repetidas: {repetidas}")

    # 5. Resumen estadístico (solo si hay columnas numéricas)
    numericas = datos.select_dtypes(include="number")
    if numericas.shape[1] == 0:
        print("\n5) Resumen estadístico: no se puede.")
        print("   Todas las columnas son TEXTO. Hay que limpiar los datos (opción 3).")
    else:
        print("\n5) Resumen estadístico de las columnas numéricas:")
        print("   count = cuántos datos · mean = media · std = cuánto varían")
        print("   min / max = mínimo y máximo · 25% 50% 75% = cuartiles (50% = mediana)\n")
        # .describe() calcula todo eso; .round(1) redondea a 1 decimal; .T gira la tabla
        print(numericas.describe().round(1).T)

    # Si existe la columna calidad, contamos cuántas filas hay de cada tipo
    if "calidad" in datos.columns:
        print("\n6) Cuántas filas hay de cada calidad del aire:")
        print(datos["calidad"].value_counts().to_string())

def columna_mostrar(datos, columnaSort):
    columnas = [columnaSort]
    for columna in datos.columns.drop(columnaSort):
        columnAdd = input(f"Desea agregar esta columna '{columna}'?(si or 1, no or 0): ")
        if columnAdd.lower() in VALORES_SI or columnAdd.lower() == "1" :
            columnas.append(columna)
    return columnas

def ordenar_By(datos):
    columnasToShow = datos.columns
    ordenarBy = pedir_columna(datos, "Escoja la columna a ordenar", "NO2")
    if (ordenarBy not in datos.columns) and ordenarBy is None:
        print("Error al momento de escoger la columna")
        return
    allOrNotColumns = input("Desea escoger las columnas?(si or 1, no or 0): ")
    if allOrNotColumns.lower() in VALORES_SI or allOrNotColumns == "1":
        columnasToShow = columna_mostrar(datos, ordenarBy)        
    dataToShow = datos.sort_values(ordenarBy, ascending=False)

    print(dataToShow[columnasToShow].head(8))

def isdatosNumeric(datos):
    if datos.select_dtypes(include="number").shape[1] == 0:
        print("⚠️  Todavía no hay columnas numéricas: todo es texto.")
        print("   Primero limpia los datos (opción 3).")
        return False
    return True

def most_Contaminate(datos):
    # Si no hay columnas numéricas, no se puede dibujar nada
    if not isdatosNumeric(datos):
        return
    datosMostCont = datos.groupby("estacion")
    mostContaminate = datosMostCont[["NO2", "PM10"]].mean().round(2)
    print(mostContaminate)

def check_umbral_By(datos):
    if not isdatosNumeric(datos):
        return
    columna = pedir_columna(datos, "Escoja la columna a revisar en el umbral", datos.columns[0])
    umbralPM10 = input("Dime el umbral que deseas revisar de PM10: ")
    dataUmbral = datos[(datos["PM10"] > float(umbralPM10))].groupby(columna)
    dataUmbral = dataUmbral["hora"].size()

    print(dataUmbral)
