"""
ml_clasificacion.py · Predecir una CATEGORÍA
=============================================

Pregunta: "¿La calidad del aire será Buena, Regular o Mala?"

Comparamos dos modelos:

    1. ÁRBOL DE DECISIÓN
       Hace preguntas de sí o no, una detrás de otra:
       "¿viento < 2?" → sí → "¿hora = 18?" → sí → "Mala".
       Es fácil de entender. max_depth=5 → como mucho 5 preguntas seguidas,
       para que no se aprenda los datos de memoria.

    2. RANDOM FOREST
       Muchos árboles distintos que "votan". Gana la categoría más votada.

⚠️ CUIDADO CON LA TRAMPA (fuga de datos)
   La columna 'calidad' se CALCULA a partir de NO2 y PM10.
   Si dejamos esas columnas, el modelo acierta casi el 100 %... pero no ha
   aprendido nada: simplemente ha descubierto la fórmula.
   Probad primero sin quitar nada y luego quitando NO2,PM10.
"""

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from utilidades import elegir_columnas, dividir, pedir_valores, quiere_predecir
from metricas import metricas_clasificacion, grafico_matriz_confusion

CATEGORIAS = ["Buena", "Regular", "Mala"]     # en este orden salen en la matriz


def clasificacion(datos):
    print("\n" + "=" * 50)
    print("  CLASIFICACIÓN de la calidad del aire")
    print("=" * 50)
    print("Cuántas filas hay de cada categoría:")
    print(datos["calidad"].value_counts().to_string())

    X, y = elegir_columnas(datos, "calidad")
    if X is None:
        return

    # Aviso si el alumno está haciendo trampa
    if "NO2" in X.columns or "PM10" in X.columns:
        print("\n⚠️  Estás usando NO2 o PM10. La calidad se calcula con ellas...")
        print("   ¿Qué crees que va a pasar con la nota?")

    X_entreno, X_prueba, y_entreno, y_prueba = dividir(X, y)

    modelos = {
        "Árbol de decisión": DecisionTreeClassifier(max_depth=5, random_state=42),
        "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
    }

    print("\nEntreno los modelos y los examino con los datos de prueba:")
    resultados = {}
    for nombre, modelo in modelos.items():
        modelo.fit(X_entreno, y_entreno)
        y_predicho = modelo.predict(X_prueba)
        resultados[nombre] = metricas_clasificacion(nombre, y_prueba, y_predicho)

    mejor = max(resultados, key=resultados.get)
    print(f"\n🏆 El mejor modelo es: {mejor} (F1 = {resultados[mejor]:.2f})")

    modelo_mejor = modelos[mejor]
    grafico_matriz_confusion(mejor, y_prueba, modelo_mejor.predict(X_prueba), CATEGORIAS)
    print("   Mira la matriz: ¿con qué categorías se confunde más?")
    print("   ¿Es igual de grave decir 'Buena' cuando es 'Mala' que al revés?")

    while quiere_predecir():
        fila = pedir_valores(X)
        prediccion = modelo_mejor.predict(fila)[0]
        # predict_proba → la probabilidad de cada categoría
        probabilidades = modelo_mejor.predict_proba(fila)[0]
        seguridad = probabilidades.max() * 100
        print(f"\n👉 {mejor} predice: calidad {prediccion} (seguridad: {seguridad:.0f} %)")
