# =====================================================
#  PROYECTO: CALIDAD DEL AIRE EN GIJÓN (versión sencilla)
#  Este archivo solo tiene el MENÚ PRINCIPAL.
#  El trabajo de verdad está en los otros archivos .py
# =====================================================

# Estas 3 líneas ocultan los avisos de TensorFlow (no son errores)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"

# Traemos las funciones de nuestros otros archivos
import carga
import exploracion
import limpieza
import graficos
import menu_ml
import menu_redes

# Aquí guardaremos la tabla de datos. Al principio está vacía.
datos = None

while True:
    print()
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Cargar el CSV")
    print("2. Describir los datos")
    print("3. Limpiar los datos")
    print("4. Gráficos")
    print("5. Machine Learning")
    print("6. Redes neuronales")
    print("0. Salir")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        datos = carga.cargar_csv()

    elif opcion == "0":
        print("¡Hasta luego!")
        break

    # Para el resto de opciones hace falta haber cargado antes el CSV
    elif datos is None:
        print("Primero carga el CSV (opción 1).")

    elif opcion == "2":
        exploracion.describir(datos)

    elif opcion == "3":
        datos = limpieza.limpiar(datos)

    elif opcion == "4":
        graficos.menu_graficos(datos)

    elif opcion == "5":
        menu_ml.menu_ml(datos)

    elif opcion == "6":
        menu_redes.menu_redes(datos)

    else:
        print("Opción no válida.")
