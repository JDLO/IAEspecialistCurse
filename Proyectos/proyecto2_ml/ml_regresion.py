"""
ml_regresion.py · Predecir un NÚMERO
=====================================

Pregunta: "Sabiendo la hora, la estación, el tiempo que hace...
           ¿cuánto NO2 habrá?"

Comparamos dos modelos:

    1. REGRESIÓN LINEAL
       Busca la "mejor línea recta". Es sencillo y rápido, pero solo ve
       relaciones en línea recta. Por ejemplo, no entiende bien que el NO2
       sube a las 9, baja a mediodía y vuelve a subir a las 18.

    2. RANDOM FOREST ("bosque aleatorio")
       Entrena muchos árboles de decisión (100), cada uno con una parte
       distinta de los datos, y hace la media de lo que dicen todos.
       Ve relaciones que no son rectas. Suele acertar más, pero es más lento
       y más difícil de explicar.

Los pasos son SIEMPRE los mismos en scikit-learn:
    1. Elegir X e y          2. Dividir en entrenamiento y prueba
    3. modelo.fit(...)       → el modelo aprende
    4. modelo.predict(...)   → el modelo hace el examen
    5. Calcular métricas
"""

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor

from utilidades import elegir_columnas, dividir, pedir_valores, quiere_predecir
from metricas import metricas_regresion, grafico_real_vs_predicho


def regresion(datos):
    print("\n" + "=" * 50)
    print("  REGRESIÓN")
    print("=" * 50)

    # 1. ¿Qué número queremos predecir?
    opciones = ["NO2", "PM10", "O3", "temperatura"]
    objetivo = input(f"¿Qué columna quieres predecir? {opciones} (Enter = NO2): ").strip() or "NO2"
    if objetivo not in opciones:
        print("❌ Columna no válida.")
        return

    X, y = elegir_columnas(datos, objetivo)
    if X is None:
        return

    # 2. Dividir
    X_entreno, X_prueba, y_entreno, y_prueba = dividir(X, y)

    # 3. Creamos los dos modelos. Un diccionario: nombre → modelo
    #    n_estimators=100 → número de árboles del bosque
    modelos = {
        "Regresión Lineal": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1),
    }

    print("\nEntreno los modelos y los examino con los datos de prueba:")
    resultados = {}                           # aquí guardamos el R² de cada modelo
    for nombre, modelo in modelos.items():
        modelo.fit(X_entreno, y_entreno)      # APRENDER
        y_predicho = modelo.predict(X_prueba) # EXAMEN
        resultados[nombre] = metricas_regresion(nombre, y_prueba, y_predicho)

    # 4. ¿Cuál ha sido el mejor? El que tenga el R² más alto.
    mejor = max(resultados, key=resultados.get)
    print(f"\n🏆 El mejor modelo es: {mejor} (R² = {resultados[mejor]:.2f})")

    # 5. Gráfico del mejor modelo
    modelo_mejor = modelos[mejor]
    grafico_real_vs_predicho(mejor, y_prueba, modelo_mejor.predict(X_prueba), objetivo)

    # 6. Si es un Random Forest, nos dice qué columnas le han servido más
    if mejor == "Random Forest":
        print("\n¿Qué columnas le han servido más al Random Forest? (importancia)")
        importancias = sorted(zip(X.columns, modelo_mejor.feature_importances_),
                              key=lambda par: par[1], reverse=True)
        for columna, importancia in importancias:
            barra = "█" * int(importancia * 50)
            print(f"   {columna:<14} {importancia:.2f} {barra}")

    # 7. Predicción con valores inventados por el usuario
    while quiere_predecir():
        fila = pedir_valores(X)
        prediccion = modelo_mejor.predict(fila)[0]
        print(f"\n👉 {mejor} predice: {objetivo} = {prediccion:.1f}")
