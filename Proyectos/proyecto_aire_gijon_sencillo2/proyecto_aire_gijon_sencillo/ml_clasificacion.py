# =====================================================
#  CLASIFICACIÓN: predecir una CATEGORÍA
#  Modelos: Árbol de decisión y Random Forest
# =====================================================
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import ConfusionMatrixDisplay
import utilidades
import metricas


def clasificacion(datos):
    objetivo = utilidades.pedir_columna(datos, "¿Qué columna quieres predecir?", "calidad")
    X_train, X_test, y_train, y_test = utilidades.preparar_datos(datos, objetivo)
    print()

    # Modelo 1: Árbol de decisión (hace preguntas del tipo "¿viento > 3?")
    arbol = DecisionTreeClassifier(max_depth=5, random_state=42)
    arbol.fit(X_train, y_train)
    pred_arbol = arbol.predict(X_test)
    f1_arbol = metricas.metricas_clasificacion("Árbol de decisión", y_test, pred_arbol)

    # Modelo 2: Random Forest (muchos árboles que votan)
    bosque = RandomForestClassifier(n_estimators=100, random_state=42)
    bosque.fit(X_train, y_train)
    pred_bosque = bosque.predict(X_test)
    f1_bosque = metricas.metricas_clasificacion("Random Forest", y_test, pred_bosque)

    # ¿Cuál es el mejor? El que tenga el F1 más alto
    if f1_bosque > f1_arbol:
        mejor, nombre_mejor, pred_mejor = bosque, "Random Forest", pred_bosque
    else:
        mejor, nombre_mejor, pred_mejor = arbol, "Árbol de decisión", pred_arbol
    print(f"*** El mejor modelo es: {nombre_mejor} (F1 más alto) ***")

    # Gráfico de la matriz de confusión del mejor modelo
    ConfusionMatrixDisplay.from_predictions(y_test, pred_mejor, cmap="Blues")
    utilidades.mostrar_grafico(f"clasificacion_{objetivo}")

    # Predicción con valores escritos por ti, usando el mejor modelo
    utilidades.predecir_con_mis_valores(mejor, X_train, objetivo)
