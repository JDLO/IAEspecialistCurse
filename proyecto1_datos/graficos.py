"""
graficos.py · Visualizar los datos
===================================

Un gráfico enseña en un segundo lo que una tabla de 8.000 filas esconde.
Usamos la librería matplotlib.

Gráficos disponibles:
    1. Histograma      → ¿cómo se reparten los valores de una columna?
    2. Media por hora  → ¿a qué horas hay más contaminación?
    3. Por estación    → ¿qué estación está más contaminada?
    4. Por mes         → ¿cambia la contaminación a lo largo del año?
    5. Correlación     → ¿qué columnas suben o bajan juntas?
    6. Dispersión      → una columna frente a otra, punto a punto

Cada gráfico se ENSEÑA en una ventana y se GUARDA en la carpeta graficos/.
OJO: el programa se queda esperando hasta que cierras la ventana.
"""

import os
import matplotlib.pyplot as plt
import pandas as pd

CARPETA_GRAFICOS = "graficos"


# ----------------------------------------------------------------------
# Funciones de ayuda
# ----------------------------------------------------------------------
def guardar_y_mostrar(nombre_archivo):
    """Guarda el gráfico actual en graficos/ y lo enseña en pantalla."""
    os.makedirs(CARPETA_GRAFICOS, exist_ok=True)   # crea la carpeta si no existe
    ruta = os.path.join(CARPETA_GRAFICOS, nombre_archivo)
    plt.tight_layout()                              # que no se corten los textos
    plt.savefig(ruta, dpi=120)
    print(f"📊 Gráfico guardado en {ruta}  (cierra la ventana para seguir)")
    plt.show()
    plt.close()


def pedir_columna(datos, mensaje, por_defecto):
    """Pide el nombre de una columna numérica. Enter = la columna por defecto."""
    numericas = list(datos.select_dtypes(include="number").columns)
    print(f"Columnas numéricas: {', '.join(numericas)}")
    columna = input(f"{mensaje} (Enter = {por_defecto}): ").strip() or por_defecto
    if columna not in numericas:
        print(f"❌ '{columna}' no es una columna numérica.")
        return None
    return columna


# ----------------------------------------------------------------------
# Los gráficos
# ----------------------------------------------------------------------
def histograma(datos):
    columna = pedir_columna(datos, "¿De qué columna?", "NO2")
    if columna is None:
        return
    plt.figure(figsize=(8, 5))
    # bins = en cuántas "cajas" dividimos los valores
    plt.hist(datos[columna], bins=40, color="steelblue", edgecolor="white")
    plt.axvline(datos[columna].mean(), color="red", linestyle="--", label="media")
    plt.axvline(datos[columna].median(), color="orange", linestyle="--", label="mediana")
    plt.title(f"Histograma de {columna}")
    plt.xlabel(columna)
    plt.ylabel("Número de mediciones")
    plt.legend()
    guardar_y_mostrar(f"histograma_{columna}.png")
    print("   Pregunta: ¿la media y la mediana están en el mismo sitio? ¿Por qué?")


def media_por_hora(datos):
    columna = pedir_columna(datos, "¿De qué columna?", "NO2")
    if columna is None:
        return
    # groupby("hora") → junta las filas que tienen la misma hora
    # .mean()         → calcula la media de cada grupo
    medias = datos.groupby("hora")[columna].mean()
    plt.figure(figsize=(8, 5))
    plt.plot(medias.index, medias.values, marker="o", color="darkred")
    plt.xticks(medias.index)
    plt.title(f"{columna} medio según la hora del día")
    plt.xlabel("Hora")
    plt.ylabel(f"{columna} medio")
    plt.grid(alpha=0.3)
    guardar_y_mostrar(f"por_hora_{columna}.png")
    print("   Pregunta: ¿a qué horas sube? ¿Qué pasa a esas horas en la ciudad?")


def media_por_estacion(datos):
    columna = pedir_columna(datos, "¿De qué columna?", "NO2")
    if columna is None:
        return
    medias = datos.groupby("estacion")[columna].mean().sort_values()
    plt.figure(figsize=(8, 5))
    plt.barh(medias.index, medias.values, color=["seagreen", "goldenrod", "firebrick"])
    plt.title(f"{columna} medio en cada estación")
    plt.xlabel(f"{columna} medio")
    guardar_y_mostrar(f"por_estacion_{columna}.png")
    print("   Pregunta: ¿encaja con el tipo de zona (tráfico, industria, barrio)?")


def media_por_mes(datos):
    columna = pedir_columna(datos, "¿De qué columna?", "O3")
    if columna is None:
        return
    medias = datos.groupby("mes")[columna].mean()
    plt.figure(figsize=(8, 5))
    plt.bar(medias.index, medias.values, color="teal")
    plt.xticks(range(1, 13), ["E", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"])
    plt.title(f"{columna} medio en cada mes")
    plt.xlabel("Mes")
    plt.ylabel(f"{columna} medio")
    guardar_y_mostrar(f"por_mes_{columna}.png")
    print("   Pregunta: ¿en qué meses sube? ¿Qué tiene que ver con la temperatura?")


def correlacion(datos):
    # La correlación va de -1 a 1:
    #    1  → cuando una sube, la otra también
    #   -1  → cuando una sube, la otra baja
    #    0  → no tienen relación (en línea recta)
    columnas = ["hora", "temperatura", "viento", "lluvia", "NO2", "PM10", "O3"]
    matriz = datos[columnas].corr()
    plt.figure(figsize=(7, 6))
    plt.imshow(matriz, cmap="coolwarm", vmin=-1, vmax=1)
    plt.colorbar(label="correlación")
    plt.xticks(range(len(columnas)), columnas, rotation=45)
    plt.yticks(range(len(columnas)), columnas)
    # Escribimos el número dentro de cada casilla
    for i in range(len(columnas)):
        for j in range(len(columnas)):
            plt.text(j, i, f"{matriz.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8)
    plt.title("Matriz de correlación")
    guardar_y_mostrar("correlacion.png")
    print("   Preguntas: ¿qué baja cuando sube el viento? ¿Qué va con la temperatura?")
    print("   Cuidado: correlación no es causa. Que dos cosas vayan juntas no")
    print("   significa que una provoque la otra.")


def dispersion(datos):
    x = pedir_columna(datos, "Columna para el eje X", "viento")
    y = pedir_columna(datos, "Columna para el eje Y", "NO2")
    if x is None or y is None:
        return
    plt.figure(figsize=(8, 5))
    # alpha = transparencia: así se ve dónde se amontonan los puntos
    plt.scatter(datos[x], datos[y], s=6, alpha=0.3)
    plt.title(f"{y} frente a {x}")
    plt.xlabel(x)
    plt.ylabel(y)
    guardar_y_mostrar(f"dispersion_{x}_{y}.png")


# ----------------------------------------------------------------------
# Submenú de gráficos
# ----------------------------------------------------------------------
def menu_graficos(datos):
    # Si no hay columnas numéricas, no se puede dibujar nada
    if datos.select_dtypes(include="number").shape[1] == 0:
        print("⚠️  Todavía no hay columnas numéricas: todo es texto.")
        print("   Primero limpia los datos (opción 3).")
        return

    # Diccionario: número de opción → (texto, función que se ejecuta)
    opciones = {
        "1": ("Histograma", histograma),
        "2": ("Media por hora", media_por_hora),
        "3": ("Media por estación", media_por_estacion),
        "4": ("Media por mes", media_por_mes),
        "5": ("Correlación", correlacion),
        "6": ("Dispersión (una columna frente a otra)", dispersion),
    }
    while True:
        print("\n--- GRÁFICOS ---")
        for numero, (texto, _) in opciones.items():
            print(f"  {numero}. {texto}")
        print("  0. Volver al menú principal")
        opcion = input("Elige un gráfico: ").strip()
        if opcion == "0":
            return
        if opcion in opciones:
            funcion = opciones[opcion][1]
            funcion(datos)          # llamamos a la función elegida
        else:
            print("Opción no válida.")
