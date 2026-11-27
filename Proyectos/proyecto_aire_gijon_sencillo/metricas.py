# =====================================================
#  MÉTRICAS: cómo de bien lo hace cada modelo
# =====================================================
import pandas as pd
from sklearn.metrics import mean_absolute_error, r2_score, accuracy_score, f1_score


def metricas_regresion(nombre, y_real, y_predicho):
    # MAE: cuánto se equivoca de media (en las mismas unidades que el dato). Cuanto MENOS, mejor.
    # R²: de 0 a 1. Cuanto más cerca de 1, mejor. 0 = no acierta nada.
    mae = mean_absolute_error(y_real, y_predicho)
    r2 = r2_score(y_real, y_predicho)
    print(f"{nombre}:  MAE = {mae:.2f}   R² = {r2:.2f}")
    return r2   # devolvemos el R² para poder elegir el mejor modelo


def metricas_clasificacion(nombre, y_real, y_predicho):
    # Exactitud (accuracy): % de aciertos.
    # F1: de 0 a 1, tiene en cuenta también las clases con pocos casos. Cuanto más alto, mejor.
    exactitud = accuracy_score(y_real, y_predicho)
    f1 = f1_score(y_real, y_predicho, average="weighted")
    print(f"{nombre}:  Exactitud = {exactitud:.2f}   F1 = {f1:.2f}")

    # Matriz de confusión: filas = lo real, columnas = lo que ha dicho el modelo
    print("Matriz de confusión (filas = real, columnas = predicho):")
    print(pd.crosstab(pd.Series(list(y_real), name="real"),
                      pd.Series(list(y_predicho), name="predicho")))
    print()
    return f1   # devolvemos el F1 para poder elegir el mejor modelo
