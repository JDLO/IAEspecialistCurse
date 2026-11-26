"""
red_regresion.py · Red neuronal para predecir un NÚMERO
========================================================

Los pasos son casi los mismos que en el proyecto 2, con UNA diferencia
importante: hay que ESCALAR los datos.

¿POR QUÉ ESCALAR?
    Las redes neuronales aprenden mucho peor si una columna va de 0 a 12 (mes)
    y otra de 0 a 130 (O3). StandardScaler pone todas las columnas en la
    misma escala (media 0, desviación 1).

    MUY IMPORTANTE: el escalador se ajusta (fit) SOLO con los datos de
    entrenamiento, y luego se aplica (transform) a los de prueba.
    Si usáramos también los de prueba, la red "vería" el examen antes de tiempo.
"""

from tensorflow import keras
from sklearn.preprocessing import StandardScaler

from utilidades import elegir_columnas, dividir, pedir_valores, quiere_predecir
from metricas import metricas_regresion, grafico_real_vs_predicho
from redes import ARQUITECTURAS, crear_red, entrenar, grafico_perdida


def red_regresion(datos):
    print("\n" + "=" * 50)
    print("  RED NEURONAL · REGRESIÓN")
    print("=" * 50)

    # Semilla: así la red empieza siempre igual y todos sacamos resultados parecidos
    keras.utils.set_random_seed(42)

    opciones = ["NO2", "PM10", "O3", "temperatura"]
    objetivo = input(f"¿Qué columna quieres predecir? {opciones} (Enter = NO2): ").strip() or "NO2"
    if objetivo not in opciones:
        print("❌ Columna no válida.")
        return

    X, y = elegir_columnas(datos, objetivo)
    if X is None:
        return
    X_entreno, X_prueba, y_entreno, y_prueba = dividir(X, y, stratif=y)

    # ESCALAR (fit solo con entrenamiento)
    escalador = StandardScaler()
    X_entreno_esc = escalador.fit_transform(X_entreno)
    X_prueba_esc = escalador.transform(X_prueba)
    print("Escalo las columnas (StandardScaler) para que la red aprenda mejor.")

    # Entrenamos las dos redes
    redes = {}
    historiales = {}
    for nombre, capas in ARQUITECTURAS.items():
        red = crear_red(X.shape[1], capas, "regresion")
        historiales[nombre] = entrenar(red, nombre, X_entreno_esc, y_entreno)
        redes[nombre] = red

    grafico_perdida(historiales, f"Pérdida al predecir {objetivo}", f"perdida_regresion_{objetivo}.png")

    # Examen con los datos de prueba
    print("\nExamen con los datos de prueba:")
    resultados = {}
    for nombre, red in redes.items():
        # predict devuelve una tabla de una columna; .flatten() la deja en una lista
        y_predicho = red.predict(X_prueba_esc, verbose=0).flatten()
        resultados[nombre] = metricas_regresion(nombre, y_prueba, y_predicho)

    mejor = max(resultados, key=resultados.get)
    print(f"\n🏆 La mejor red es: {mejor} (R² = {resultados[mejor]:.2f})")
    print("   Compárala con el Random Forest del proyecto 2. ¿Quién gana?")

    red_mejor = redes[mejor]
    grafico_real_vs_predicho(mejor, y_prueba,
                             red_mejor.predict(X_prueba_esc, verbose=0).flatten(), objetivo)

    while quiere_predecir():
        fila = pedir_valores(X)
        # ¡Los valores nuevos también hay que escalarlos igual!
        fila_esc = escalador.transform(fila)
        prediccion = red_mejor.predict(fila_esc, verbose=0)[0][0]
        print(f"\n👉 {mejor} predice: {objetivo} = {prediccion:.1f}")
