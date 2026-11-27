# =====================================================
#  MENÚ DE MACHINE LEARNING
# =====================================================
import ml_regresion
import ml_clasificacion
import ml_clustering


def menu_ml(datos):
    if datos.select_dtypes("number").shape[1] < 2:
        print("Todavía no hay columnas numéricas. Limpia antes los datos (opción 3).")
        return

    print()
    print("---- MACHINE LEARNING ----")
    print("1. Regresión     (predecir un número, por ejemplo el NO2)")
    print("2. Clasificación (predecir una categoría, por ejemplo la calidad)")
    print("3. Clustering    (hacer grupos parecidos)")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        ml_regresion.regresion(datos)
    elif opcion == "2":
        ml_clasificacion.clasificacion(datos)
    elif opcion == "3":
        ml_clustering.clustering(datos)
    else:
        print("Opción no válida.")
