"""
PROYECTO 2 · Machine Learning con scikit-learn
===============================================

ESTE ES EL ARCHIVO QUE HAY QUE EJECUTAR (botón ▶ o `python main.py`).

Partimos del CSV YA LIMPIO (el que sale del proyecto 1) y probamos
los tres tipos de problema clásicos del Machine Learning:

    REGRESIÓN      → predecir un NÚMERO          (¿cuánto NO2 habrá?)
    CLASIFICACIÓN  → predecir una CATEGORÍA      (¿calidad Buena, Regular o Mala?)
    CLUSTERING     → hacer GRUPOS sin respuesta  (¿qué tipos de días hay?)

En regresión y clasificación entrenamos DOS modelos y los comparamos.

Archivos:
    carga.py            → opción 1 (leer el CSV limpio)
    ml_regresion.py     → opción 2
    ml_clasificacion.py → opción 3
    ml_clustering.py    → opción 4
    metricas.py         → calcula y explica las métricas
    utilidades.py       → funciones comunes (pedir columnas, dividir datos...)
"""

from carga import cargar_csv
from ml_regresion import regresion
from ml_clasificacion import clasificacion
from ml_clustering import clustering


def mostrar_menu():
    print()
    print("=" * 50)
    print("  PROYECTO 2 · MACHINE LEARNING")
    print("=" * 50)
    print("  1. Cargar el CSV limpio")
    print("  2. Regresión      (predecir un número)")
    print("  3. Clasificación  (predecir la calidad del aire)")
    print("  4. Clustering     (hacer grupos)")
    print("  0. Salir")
    print("=" * 50)


def main():
    datos = None
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "0":
            print("¡Hasta luego!")
            break
        if opcion in ("2", "3", "4") and datos is None:
            print("⚠️  Primero tienes que cargar el CSV (opción 1).")
            continue

        if opcion == "1":
            datos = cargar_csv()
        elif opcion == "2":
            regresion(datos)
        elif opcion == "3":
            clasificacion(datos)
        elif opcion == "4":
            clustering(datos)
        else:
            print("Opción no válida. Escribe un número del menú.")


if __name__ == "__main__":
    main()
