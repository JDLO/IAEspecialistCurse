"""
PROYECTO 3 · Redes neuronales con Keras
========================================

ESTE ES EL ARCHIVO QUE HAY QUE EJECUTAR (botón ▶ o `python main.py`).

Hacemos lo mismo que en el proyecto 2 (regresión y clasificación),
pero ahora con REDES NEURONALES. Para cada problema entrenamos dos redes:

    Red pequeña:  entrada → 8 neuronas → salida
    Red grande:   entrada → 32 neuronas → 16 neuronas → salida

y el programa elige la mejor. ¿Más grande es siempre mejor? Lo veremos.

Archivos:
    carga.py             → opción 1 (leer el CSV limpio)
    redes.py             → cómo se CONSTRUYE y ENTRENA una red (lo importante)
    red_regresion.py     → opción 2 (predecir el NO2)
    red_clasificacion.py → opción 3 (predecir la calidad)
    metricas.py          → métricas y gráficos
    utilidades.py        → funciones comunes
"""

import os

# TensorFlow escribe muchos mensajes técnicos al arrancar. Esta línea los oculta.
# Tiene que ir ANTES de importar nada que use TensorFlow.
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"

from carga import cargar_csv
from red_regresion import red_regresion
from red_clasificacion import red_clasificacion


def mostrar_menu():
    print()
    print("=" * 50)
    print("  PROYECTO 3 · REDES NEURONALES")
    print("=" * 50)
    print("  1. Cargar el CSV limpio")
    print("  2. Red neuronal de regresión      (predecir un número)")
    print("  3. Red neuronal de clasificación  (predecir la calidad)")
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
        if opcion in ("2", "3") and datos is None:
            print("⚠️  Primero tienes que cargar el CSV (opción 1).")
            continue

        if opcion == "1":
            datos = cargar_csv()
        elif opcion == "2":
            red_regresion(datos)
        elif opcion == "3":
            red_clasificacion(datos)
        else:
            print("Opción no válida. Escribe un número del menú.")


if __name__ == "__main__":
    main()
