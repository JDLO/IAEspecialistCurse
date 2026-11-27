# =====================================================
#  GRÁFICOS: pintar los datos
# =====================================================
import matplotlib.pyplot as plt
import utilidades


def menu_graficos(datos):
    if datos.select_dtypes("number").shape[1] < 2:
        print("Todavía no hay columnas numéricas. Limpia antes los datos (opción 3).")
        return

    print()
    print("---- GRÁFICOS ----")
    print("1. Histograma de una columna")
    print("2. Media de una columna por hora del día")
    print("3. Correlación entre columnas")
    opcion = input("Elige una opción: ")

    if opcion == "1":
        histograma(datos)
    elif opcion == "2":
        por_hora(datos)
    elif opcion == "3":
        correlacion(datos)
    else:
        print("Opción no válida.")


def histograma(datos):
    columna = utilidades.pedir_columna(datos, "¿Qué columna quieres pintar?", "NO2")
    plt.hist(datos[columna], bins=30, color="steelblue", edgecolor="white")
    plt.title(f"Histograma de {columna}")
    plt.xlabel(columna)
    plt.ylabel("Número de mediciones")
    utilidades.mostrar_grafico(f"histograma_{columna}")


def por_hora(datos):
    columna = utilidades.pedir_columna(datos, "¿Qué columna quieres ver por hora?", "NO2")
    # groupby: agrupa las filas por hora y calcula la media de cada grupo
    medias = datos.groupby("hora")[columna].mean()
    plt.bar(medias.index, medias.values, width=2, color="darkorange")
    plt.title(f"{columna} medio según la hora del día")
    plt.xlabel("Hora")
    plt.ylabel(columna)
    utilidades.mostrar_grafico(f"por_hora_{columna}")


def correlacion(datos):
    # La correlación va de -1 a 1: cerca de 1 o -1 = muy relacionadas, cerca de 0 = nada
    tabla = datos.select_dtypes("number").corr().round(2)
    print(tabla)
    plt.imshow(tabla, cmap="coolwarm", vmin=-1, vmax=1)
    plt.colorbar()
    plt.xticks(range(len(tabla)), tabla.columns, rotation=45, ha="right")
    plt.yticks(range(len(tabla)), tabla.columns)
    plt.title("Correlación entre columnas")
    utilidades.mostrar_grafico("correlacion")
