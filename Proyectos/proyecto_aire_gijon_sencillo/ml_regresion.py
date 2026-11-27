# =====================================================
#  REGRESIÓN: predecir un NÚMERO
#  Modelos: Regresión Lineal y Random Forest
# =====================================================
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import utilidades
import metricas


def regresion(datos):
    objetivo = utilidades.pedir_columna(datos, "¿Qué columna quieres predecir?", "NO2")
    X_train, X_test, y_train, y_test = utilidades.preparar_datos(datos, objetivo)
    print()

    # Modelo 1: Regresión Lineal (busca la mejor línea recta)
    lineal = LinearRegression()
    lineal.fit(X_train, y_train)               # entrenar
    pred_lineal = lineal.predict(X_test)       # predecir con datos que no ha visto
    r2_lineal = metricas.metricas_regresion("Regresión Lineal", y_test, pred_lineal)

    # Modelo 2: Random Forest (muchos árboles de decisión que votan)
    bosque = RandomForestRegressor(n_estimators=100, random_state=42)
    bosque.fit(X_train, y_train)
    pred_bosque = bosque.predict(X_test)
    r2_bosque = metricas.metricas_regresion("Random Forest   ", y_test, pred_bosque)

    # ¿Cuál es el mejor? El que tenga el R² más alto
    if r2_bosque > r2_lineal:
        mejor, nombre_mejor, pred_mejor = bosque, "Random Forest", pred_bosque
    else:
        mejor, nombre_mejor, pred_mejor = lineal, "Regresión Lineal", pred_lineal
    print()
    print(f"*** El mejor modelo es: {nombre_mejor} (R² más alto) ***")

    # Gráfico: valor real frente a valor predicho. Si acierta, los puntos caen sobre la línea roja.
    plt.scatter(y_test, pred_mejor, s=5, alpha=0.4)
    plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], color="red")
    plt.title(f"{nombre_mejor}: {objetivo} real vs predicho")
    plt.xlabel("Real")
    plt.ylabel("Predicho")
    utilidades.mostrar_grafico(f"regresion_{objetivo}")

    # Predicción con valores escritos por ti, usando el mejor modelo
    utilidades.predecir_con_mis_valores(mejor, X_train, objetivo)
