"""
redes.py · Construir y entrenar una red neuronal
=================================================

¿QUÉ ES UNA RED NEURONAL?
    Es un montón de "neuronas" organizadas en CAPAS. Cada neurona:
        1. recibe números de la capa anterior,
        2. multiplica cada uno por un PESO y los suma,
        3. pasa el resultado por una "función de activación".
    Entrenar la red = ir ajustando los pesos para que se equivoque menos.

    Capa de ENTRADA → una neurona por cada columna (hora, viento...)
    Capas OCULTAS   → donde la red "aprende" combinaciones
    Capa de SALIDA  → la respuesta:
                        regresión     → 1 neurona (el número)
                        clasificación → 1 neurona por categoría (Buena, Regular, Mala)

PALABRAS CLAVE
    Dense       → capa en la que cada neurona está conectada con TODAS las anteriores.
    ReLU        → activación de las capas ocultas: si el número es negativo lo pone a 0.
                  Es lo que permite aprender relaciones que no son rectas.
    Softmax     → activación de salida en clasificación: convierte los números en
                  probabilidades que suman 100 %.
    Pérdida     → (loss) cuánto se equivoca la red. Entrenar = hacerla bajar.
    Adam        → el "optimizador": la receta para ir corrigiendo los pesos.
    Epoch       → una vuelta completa a todos los datos de entrenamiento.
    Batch       → la red no mira las filas de una en una sino en grupos (de 32).
    Validación  → apartamos un 20 % del entrenamiento para vigilar si la red
                  está aprendiendo de verdad o memorizando.

SOBREAJUSTE (overfitting)
    Si la pérdida de ENTRENAMIENTO sigue bajando pero la de VALIDACIÓN sube,
    la red se está aprendiendo los datos de memoria. Lo veremos en la gráfica.
"""

import matplotlib.pyplot as plt
import numpy as np
from tensorflow import keras
from tensorflow.keras import layers

from utilidades import guardar_y_mostrar

EPOCHS = 50           # vueltas completas a los datos
TAMANO_BATCH = 32     # filas que mira la red de cada vez

# Neuronas de las capas ocultas de cada red
ARQUITECTURAS = {
    "Red pequeña": [8],         # entrada → 8 → salida
    "Red grande": [32, 16],     # entrada → 32 → 16 → salida
}


def crear_red(n_entradas, capas_ocultas, tipo, n_categorias=None):
    """
    Construye una red neuronal.
        n_entradas    → cuántas columnas tiene X
        capas_ocultas → lista con las neuronas de cada capa oculta, p. ej. [32, 16]
        tipo          → "regresion" o "clasificacion"
        n_categorias  → solo en clasificación (en nuestro caso, 3)
    """
    # Sequential = las capas van una detrás de otra, en orden
    red = keras.Sequential()
    red.add(keras.Input(shape=(n_entradas,)))           # capa de entrada

    for neuronas in capas_ocultas:                       # capas ocultas
        red.add(layers.Dense(neuronas, activation="relu"))

    if tipo == "regresion":
        # Salida: 1 neurona sin activación → puede dar cualquier número
        red.add(layers.Dense(1))
        # mse = error cuadrático medio (la pérdida típica en regresión)
        red.compile(optimizer="adam", loss="mse", metrics=["mae"])
    else:
        # Salida: una neurona por categoría, con softmax → probabilidades
        red.add(layers.Dense(n_categorias, activation="softmax"))
        # sparse_categorical_crossentropy = la pérdida típica en clasificación
        # cuando las categorías son números 0, 1, 2...
        red.compile(optimizer="adam", loss="sparse_categorical_crossentropy",
                    metrics=["accuracy"])
    return red


def entrenar(red, nombre, X_entreno, y_entreno):
    """Entrena la red y devuelve el 'historial' (la pérdida en cada epoch)."""
    print(f"\n🧠 {nombre}")
    # summary() enseña las capas y cuántos PESOS (parámetros) tiene que aprender
    red.summary()
    print(f"   Entrenando {EPOCHS} epochs... (unos segundos)")
    historial = red.fit(
        X_entreno, np.asarray(y_entreno),   # Keras prefiere arrays de numpy
        epochs=EPOCHS,
        batch_size=TAMANO_BATCH,
        validation_split=0.2,   # 20 % del entrenamiento para vigilar
        verbose=0,              # 0 = no escribir nada mientras entrena
    )
    perdida_final = historial.history["loss"][-1]
    perdida_validacion = historial.history["val_loss"][-1]
    print(f"   Pérdida final → entrenamiento: {perdida_final:.3f} · validación: {perdida_validacion:.3f}")
    return historial


def grafico_perdida(historiales, titulo, nombre_archivo):
    """Dibuja la curva de pérdida de cada red: entrenamiento y validación."""
    plt.figure(figsize=(11, 4))
    for i, (nombre, historial) in enumerate(historiales.items(), start=1):
        plt.subplot(1, len(historiales), i)      # un dibujo al lado del otro
        plt.plot(historial.history["loss"], label="entrenamiento")
        plt.plot(historial.history["val_loss"], label="validación")
        plt.title(nombre)
        plt.xlabel("Epoch")
        plt.ylabel("Pérdida")
        plt.legend()
        plt.grid(alpha=0.3)
    plt.suptitle(titulo)
    guardar_y_mostrar(nombre_archivo)
    print("   Las dos curvas deberían bajar juntas. Si la de validación sube")
    print("   mientras la de entrenamiento baja → SOBREAJUSTE.")
