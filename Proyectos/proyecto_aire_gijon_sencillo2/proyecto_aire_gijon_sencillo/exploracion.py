# =====================================================
#  EXPLORACIÓN: echar un primer vistazo a los datos
# =====================================================


def describir(datos):
    print()
    print("---- Tamaño ----")
    print(f"{datos.shape[0]} filas y {datos.shape[1]} columnas")

    print()
    print("---- Primeras 5 filas ----")
    print(datos.head())

    print()
    print("---- Tipo de cada columna ----")
    # object = texto | int64 / float64 = números
    print(datos.dtypes)

    print()
    print("---- Valores vacíos en cada columna ----")
    print(datos.isna().sum())

    print()
    print(f"---- Filas repetidas: {datos.duplicated().sum()} ----")

    print()
    print("---- Resumen de las columnas numéricas ----")
    numericas = datos.select_dtypes("number")
    if numericas.shape[1] == 0:
        print("No hay columnas numéricas. ¡Hay que limpiar los datos! (opción 3)")
    else:
        print(numericas.describe().round(1))
