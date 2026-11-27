# =====================================================
#  REDES NEURONALES con Keras
#  Entrenamos DOS redes y nos quedamos con la mejor:
#    - Red pequeña: entrada -> 8 neuronas -> salida
#    - Red grande:  entrada -> 32 neuronas -> 16 neuronas -> salida
# =====================================================
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler, LabelEncoder
import utilidades
import metricas

EPOCHS = 30   # cuántas vueltas da cada red a los datos de entrenamiento

# Nombre de cada red y sus capas ocultas (cuántas neuronas tiene cada capa)
REDES = {
    "Red pequeña (8)": [8],
    "Red grande (32-16)": [32, 16],
}


def crear_red(num_entradas, capas, num_salidas, activacion_salida):
    """Construye una red con las capas que le digamos."""
    from tensorflow import keras
    red = keras.Sequential()
    red.add(keras.Input(shape=(num_entradas,)))
    for neuronas in capas:
        red.add(keras.layers.Dense(neuronas, activation="relu"))
    red.add(keras.layers.Dense(num_salidas, activation=activacion_salida))
    return red


def red_regresion(datos):
    print("Cargando TensorFlow (tarda unos segundos)...")
    objetivo = utilidades.pedir_columna(datos, "¿Qué columna quieres predecir?", "NO2")
    X_train, X_test, y_train, y_test = utilidades.preparar_datos(datos, objetivo)

    # Las redes necesitan los datos escalados. El escalador aprende SOLO con el entrenamiento.
    escalador = StandardScaler()
    X_train_esc = escalador.fit_transform(X_train)
    X_test_esc = escalador.transform(X_test)

    mejor_r2 = -999
    for nombre, capas in REDES.items():
        print()
        print(f"Entrenando {nombre}...")
        red = crear_red(X_train_esc.shape[1], capas, 1, None)   # 1 neurona de salida = 1 número
        red.compile(optimizer="adam", loss="mse")
        # validation_split=0.2 aparta un 20 % para vigilar si aprende bien
        historial = red.fit(X_train_esc, y_train, epochs=EPOCHS, validation_split=0.2, verbose=0)

        prediccion = red.predict(X_test_esc, verbose=0).flatten()
        r2 = metricas.metricas_regresion(nombre, y_test, prediccion)

        # Nos quedamos con la red que tenga el R² más alto
        if r2 > mejor_r2:
            mejor_r2, mejor_red, mejor_nombre, mejor_historial = r2, red, nombre, historial

    print()
    print(f"*** La mejor red es: {mejor_nombre} (R² más alto) ***")
    pintar_perdida(mejor_historial, mejor_nombre, f"red_regresion_{objetivo}")

    # Predicción con valores escritos por ti, usando la mejor red
    while utilidades.quiere_predecir():
        fila = utilidades.pedir_valores(X_train)
        fila_esc = escalador.transform(fila)       # hay que escalarla igual que al entrenar
        resultado = mejor_red.predict(fila_esc, verbose=0)[0][0]
        print(f">>> Predicción de {objetivo}: {resultado:.1f}")
        print()


def red_clasificacion(datos):
    print("Cargando TensorFlow (tarda unos segundos)...")
    objetivo = utilidades.pedir_columna(datos, "¿Qué columna quieres predecir?", "calidad")
    X_train, X_test, y_train, y_test = utilidades.preparar_datos(datos, objetivo)

    escalador = StandardScaler()
    X_train_esc = escalador.fit_transform(X_train)
    X_test_esc = escalador.transform(X_test)

    # La red solo entiende números: convertimos las categorías en 0, 1, 2...
    codificador = LabelEncoder()
    y_train_num = codificador.fit_transform(y_train)
    num_clases = len(codificador.classes_)

    mejor_f1 = -1
    for nombre, capas in REDES.items():
        print()
        print(f"Entrenando {nombre}...")
        # 1 neurona de salida por cada categoría. softmax las convierte en probabilidades.
        red = crear_red(X_train_esc.shape[1], capas, num_clases, "softmax")
        red.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
        historial = red.fit(X_train_esc, y_train_num, epochs=EPOCHS, validation_split=0.2, verbose=0)

        # La red da una probabilidad para cada categoría: nos quedamos con la más alta
        probabilidades = red.predict(X_test_esc, verbose=0)
        prediccion = codificador.inverse_transform(probabilidades.argmax(axis=1))
        f1 = metricas.metricas_clasificacion(nombre, y_test, prediccion)

        # Nos quedamos con la red que tenga el F1 más alto
        if f1 > mejor_f1:
            mejor_f1, mejor_red, mejor_nombre, mejor_historial = f1, red, nombre, historial

    print(f"*** La mejor red es: {mejor_nombre} (F1 más alto) ***")
    pintar_perdida(mejor_historial, mejor_nombre, f"red_clasificacion_{objetivo}")

    # Predicción con valores escritos por ti, usando la mejor red
    while utilidades.quiere_predecir():
        fila = utilidades.pedir_valores(X_train)
        fila_esc = escalador.transform(fila)
        probabilidades = mejor_red.predict(fila_esc, verbose=0)[0]
        posicion = probabilidades.argmax()
        categoria = codificador.classes_[posicion]
        print(f">>> Predicción de {objetivo}: {categoria} (seguridad: {probabilidades[posicion]*100:.0f} %)")
        print()


def pintar_perdida(historial, nombre_red, nombre_archivo):
    # Si la línea de validación empieza a subir mientras la de entrenamiento baja = sobreajuste
    plt.plot(historial.history["loss"], label="entrenamiento")
    plt.plot(historial.history["val_loss"], label="validación")
    plt.title(f"{nombre_red}: pérdida (error) en cada vuelta")
    plt.xlabel("Epoch (vuelta)")
    plt.ylabel("Pérdida")
    plt.legend()
    utilidades.mostrar_grafico(nombre_archivo)
