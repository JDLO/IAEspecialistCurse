"""
PROYECTO 1 · Cargar, describir, limpiar y visualizar los datos
================================================================

ESTE ES EL ARCHIVO QUE HAY QUE EJECUTAR (botón ▶ o `python main.py`).

main.py solo tiene el MENÚ. No hace cálculos: cuando eliges una opción,
llama a una función que está en otro archivo:

    carga.py        → opción 1 (leer el CSV)
    exploracion.py  → opción 2 (describir los datos)
    limpieza.py     → opción 3 (limpiar los datos)
    graficos.py     → opción 4 (gráficos)
    carga.py        → opción 5 (guardar el CSV limpio)

Así cada archivo hace UNA sola cosa y es fácil de leer.
"""

# "import" trae a este archivo las funciones que hemos escrito en otros archivos.
import exploracion
from carga import cargar_csv, guardar_csv
from limpieza import limpiar
from graficos import menu_graficos


def mostrar_menu():
    """Escribe el menú en pantalla."""
    print()
    print("=" * 50)
    print("  PROYECTO 1 · CALIDAD DEL AIRE EN GIJÓN")
    print("=" * 50)
    print("  1. Cargar el CSV")
    print("  2. Describir los datos")
    print("  3. Limpiar los datos")
    print("  4. Gráficos")
    print("  5. Guardar el CSV limpio")
    print("  6. Ordenar por columna")
    print("  7. Estacion más contaminada")
    print("  8. Umbral PM10 por columna")
    print("  0. Salir")
    print("=" * 50)


def main():
    # 'datos' guarda la tabla con la que trabajamos.
    # Al principio vale None, que en Python significa "todavía no hay nada".
    datos = None
    opciones_num = [str(i) for i in range(2, 9)]

    # Un bucle "while True" se repite para siempre... hasta que hacemos "break".
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()   # .strip() quita espacios sobrantes

        if opcion == "0":
            print("¡Hasta luego!")
            break                                       # salimos del bucle → termina el programa

        # Las opciones 2 a 5 necesitan que antes se haya cargado el CSV.
        if opcion in opciones_num and datos is None:
            print("⚠️  Primero tienes que cargar el CSV (opción 1).")
            continue                                    # volvemos al principio del bucle

        if opcion == "1":
            datos = cargar_csv()
        elif opcion == "2":
            exploracion.describir(datos)
        elif opcion == "3":
            datos = limpiar(datos)      # limpiar() devuelve una tabla NUEVA ya limpia
        elif opcion == "4":
            menu_graficos(datos)
        elif opcion == "5":
            guardar_csv(datos)
        elif opcion == "6":
            exploracion.ordenar_By(datos)
        elif opcion == "7":
            exploracion.most_Contaminate(datos)
        elif opcion == "8":
            exploracion.check_umbral_By(datos)
        else:
            print("Opción no válida. Escribe un número del menú.")


# Esta línea significa: "si ejecutas ESTE archivo, arranca main()".
# Si otro archivo lo importa, no se ejecuta solo.
if __name__ == "__main__":
    main()
