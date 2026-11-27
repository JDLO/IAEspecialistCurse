# =====================================================
#  MENÚ DE REDES NEURONALES
# =====================================================
import redes


def menu_redes(datos):
    if datos.select_dtypes("number").shape[1] < 2:
        print("Todavía no hay columnas numéricas. Limpia antes los datos (opción 3).")
        return

    print()
    print("---- REDES NEURONALES ----")
    print("1. Red para regresión     (predecir un número)")
    print("2. Red para clasificación (predecir una categoría)")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        redes.red_regresion(datos)
    elif opcion == "2":
        redes.red_clasificacion(datos)
    else:
        print("Opción no válida.")
