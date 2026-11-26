"""
red_clasificacion.py · Red neuronal para predecir una CATEGORÍA
================================================================

Dos cosas nuevas respecto a la regresión:

1. Las redes solo entienden números, así que convertimos la calidad:
       Buena → 0     Regular → 1     Mala → 2

2. La salida tiene 3 neuronas con softmax. La red NO dice "Mala":
   dice algo como  [0.05, 0.10, 0.85]  → 5 % Buena, 10 % Regular, 85 % Mala.
   Nos quedamos con la más alta (argmax) y ese porcentaje es la SEGURIDAD.

⚠️ Igual que en el proyecto 2: si dejas NO2 y PM10 estás haciendo TRAMPA,
   porque la calidad se calcula con ellas. Prueba a quitarlas.
"""

import numpy as np
from tensorflow import keras
from sklearn.preprocessing import StandardScaler

from utilidades import elegir_columnas, dividir, pedir_valores, quiere_predecir
from metricas import metricas_clasificacion, grafico_matriz_confusion
from redes import ARQUITECTURAS, crear_red, entrenar, grafico_perdida

CATEGORIAS = ["Buena", "Regular", "Mala"]
# Diccionario texto → número:  {"Buena": 0, "Regular": 1, "Mala": 2}
A_NUMERO = {categoria: numero for numero, categoria in enumerate(CATEGORIAS)}


def red_clasificacion(datos):
    print("\n" + "=" * 50)
    print("  RED NEURONAL · CLASIFICACIÓN de la calidad")
    print("=" * 50)
    keras.utils.set_random_seed(42)

    X, y_texto = elegir_columnas(datos, "calidad")
    if X is None:
        return
    if "NO2" in X.columns or "PM10" in X.columns:
        print("\n⚠️  Estás usando NO2 o PM10. ¿Qué crees que va a pasar con la nota?")

    # Convertimos 'Buena', 'Regular', 'Mala' en 0, 1, 2
    y = y_texto.map(A_NUMERO)
    print(f"Convierto la calidad en números: {A_NUMERO}")

    X_entreno, X_prueba, y_entreno, y_prueba = dividir(X, y)

    escalador = StandardScaler()
    X_entreno_esc = escalador.fit_transform(X_entreno)
    X_prueba_esc = escalador.transform(X_prueba)

    redes = {}
    historiales = {}
    for nombre, capas in ARQUITECTURAS.items():
        red = crear_red(X.shape[1], capas, "clasificacion", n_categorias=len(CATEGORIAS))
        historiales[nombre] = entrenar(red, nombre, X_entreno_esc, y_entreno)
        redes[nombre] = red

    grafico_perdida(historiales, "Pérdida al predecir la calidad", "perdida_clasificacion.png")

    print("\nExamen con los datos de prueba:")
    resultados = {}
    predicciones = {}
    for nombre, red in redes.items():
        probabilidades = red.predict(X_prueba_esc, verbose=0)  # una fila de 3 probabilidades por medición
        y_predicho = np.argmax(probabilidades, axis=1)          # el número de la más alta
        predicciones[nombre] = y_predicho
        resultados[nombre] = metricas_clasificacion(nombre, y_prueba, y_predicho)

    mejor = max(resultados, key=resultados.get)
    print(f"\n🏆 La mejor red es: {mejor} (F1 = {resultados[mejor]:.2f})")
    print("   Compárala con el Random Forest del proyecto 2. ¿Quién gana?")

    # Para la matriz volvemos a convertir los números en texto
    reales_texto = [CATEGORIAS[n] for n in y_prueba]
    predichas_texto = [CATEGORIAS[n] for n in predicciones[mejor]]
    grafico_matriz_confusion(mejor, reales_texto, predichas_texto, CATEGORIAS)

    red_mejor = redes[mejor]
    while quiere_predecir():
        fila = pedir_valores(X)
        probabilidades = red_mejor.predict(escalador.transform(fila), verbose=0)[0]
        numero = int(np.argmax(probabilidades))
        print(f"\n👉 {mejor} predice: {CATEGORIAS[numero]} (seguridad: {probabilidades[numero] * 100:.0f} %)")
        print("   Probabilidad de cada categoría:")
        for categoria, p in zip(CATEGORIAS, probabilidades):
            print(f"      {categoria:<8} {p * 100:5.1f} % {'█' * int(p * 30)}")
