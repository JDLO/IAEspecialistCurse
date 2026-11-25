"""
metricas.py · ¿Qué tal lo ha hecho el modelo?
==============================================

Después del "examen" (los datos de prueba) comparamos lo que dice el modelo
con la respuesta real. Las métricas son la "nota" del modelo.

REGRESIÓN (predecir un número):
    MAE  → error medio. Si MAE = 8, el modelo se equivoca de media 8 µg/m³.
           Cuanto MÁS BAJO, mejor.
    R²   → de 0 a 1. Qué parte de la variación de los datos explica el modelo.
           0 = no sirve para nada · 1 = perfecto. Cuanto MÁS ALTO, mejor.

CLASIFICACIÓN (predecir una categoría):
    Exactitud → porcentaje de aciertos.
    F1        → parecido, pero tiene en cuenta las categorías con pocos casos
                (aquí 'Mala' tiene pocos casos). Cuanto MÁS ALTO, mejor.
    Matriz de confusión → filas = lo real, columnas = lo que dice el modelo.
                          Los aciertos están en la DIAGONAL.
"""

import matplotlib.pyplot as plt
from sklearn.metrics import (
    mean_absolute_error, r2_score,
    accuracy_score, f1_score, confusion_matrix,
)
from utilidades import guardar_y_mostrar


def metricas_regresion(nombre_modelo, y_real, y_predicho):
    mae = mean_absolute_error(y_real, y_predicho)
    r2 = r2_score(y_real, y_predicho)
    print(f"   {nombre_modelo:<20} MAE = {mae:6.2f}    R² = {r2:.2f}")
    return r2          # devolvemos R² para poder comparar modelos


def metricas_clasificacion(nombre_modelo, y_real, y_predicho):
    exactitud = accuracy_score(y_real, y_predicho)
    # average="macro" → calcula el F1 de cada categoría y hace la media,
    # así 'Mala' (con pocos casos) cuenta lo mismo que 'Buena'.
    f1 = f1_score(y_real, y_predicho, average="macro")
    print(f"   {nombre_modelo:<20} Exactitud = {exactitud:.2f}    F1 = {f1:.2f}")
    return f1


def grafico_real_vs_predicho(nombre_modelo, y_real, y_predicho, objetivo):
    """Si el modelo fuera perfecto, todos los puntos estarían en la línea roja."""
    plt.figure(figsize=(6, 6))
    plt.scatter(y_real, y_predicho, s=6, alpha=0.3)
    minimo, maximo = y_real.min(), y_real.max()
    plt.plot([minimo, maximo], [minimo, maximo], color="red", label="predicción perfecta")
    plt.xlabel(f"{objetivo} real")
    plt.ylabel(f"{objetivo} predicho")
    plt.title(f"{nombre_modelo}: real frente a predicho")
    plt.legend()
    guardar_y_mostrar(f"regresion_{objetivo}_{nombre_modelo.replace(' ', '_')}.png")


def grafico_matriz_confusion(nombre_modelo, y_real, y_predicho, categorias):
    matriz = confusion_matrix(y_real, y_predicho, labels=categorias)
    plt.figure(figsize=(6, 5))
    plt.imshow(matriz, cmap="Blues")
    plt.colorbar()
    plt.xticks(range(len(categorias)), categorias)
    plt.yticks(range(len(categorias)), categorias)
    plt.xlabel("Lo que dice el modelo")
    plt.ylabel("Lo real")
    # Escribimos cuántos casos hay en cada casilla
    for i in range(len(categorias)):
        for j in range(len(categorias)):
            color = "white" if matriz[i, j] > matriz.max() / 2 else "black"
            plt.text(j, i, matriz[i, j], ha="center", va="center", color=color)
    plt.title(f"Matriz de confusión · {nombre_modelo}")
    guardar_y_mostrar(f"confusion_{nombre_modelo.replace(' ', '_')}.png")
