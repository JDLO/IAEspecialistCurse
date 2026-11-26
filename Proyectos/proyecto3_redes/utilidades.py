"""
utilidades.py · Funciones que usan varios archivos
===================================================

En lugar de copiar el mismo código en la red de regresión y en la de
clasificación, lo escribimos UNA vez aquí y lo importamos donde haga falta.
(Es el mismo archivo que en el proyecto 2: así cada proyecto funciona solo.)

    elegir_columnas()   → decide qué columna predecir (y) y con cuáles (X)
    dividir()           → separa los datos en entrenamiento (80 %) y prueba (20 %)
    pedir_valores()     → pide al usuario valores para hacer una predicción
    guardar_y_mostrar() → guarda un gráfico en graficos/ y lo enseña
"""

import os
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split

CARPETA_GRAFICOS = "graficos"

# Columnas que NUNCA usamos para predecir:
#   - fecha y estacion son texto (ya tenemos 'mes' y 'estacion_num' como números)
#   - calidad es texto (y además es la respuesta en clasificación)
COLUMNAS_TEXTO = ["fecha", "estacion", "calidad"]


def elegir_columnas(datos, objetivo):
    """
    Devuelve X (las columnas con las que predecimos) e y (lo que queremos predecir).

    En ML se usan siempre estos nombres:
        X → las "pistas" (en mayúscula porque son varias columnas)
        y → la "respuesta" (en minúscula porque es una sola columna)
    """
    # Empezamos con todas las columnas menos las de texto y menos el objetivo
    candidatas = [c for c in datos.columns if c not in COLUMNAS_TEXTO and c != objetivo]
    print(f"\nPara predecir '{objetivo}' usaré: {', '.join(candidatas)}")

    # El usuario puede quitar columnas para ver cuánto empeora (o mejora) el modelo
    texto = input("¿Quieres quitar alguna? Escríbelas separadas por comas (Enter = ninguna): ").strip()
    if texto:
        quitar = [c.strip() for c in texto.split(",")]
        no_existen = [c for c in quitar if c not in candidatas]
        if no_existen:
            print(f"   (Ignoro las que no están en la lista: {', '.join(no_existen)})")
        candidatas = [c for c in candidatas if c not in quitar]
        print(f"   Ahora uso: {', '.join(candidatas)}")

    if not candidatas:
        print("❌ No queda ninguna columna para predecir.")
        return None, None

    X = datos[candidatas]
    y = datos[objetivo]
    return X, y


def dividir(X, y, stratif=None):
    """
    Separa los datos en dos partes:
        - ENTRENAMIENTO (80 %): el modelo aprende con estas filas.
        - PRUEBA (20 %): el "examen". Son filas que el modelo NUNCA ha visto.

    random_state=42 → la división "al azar" sale siempre igual,
    así todos en clase obtenemos los mismos resultados.
    """
    X_entreno, X_prueba, y_entreno, y_prueba = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=stratif
    )
    print(f"\nDivido los datos: {len(X_entreno)} filas para entrenar y {len(X_prueba)} para el examen.")
    return X_entreno, X_prueba, y_entreno, y_prueba


def pedir_valores(X):
    """
    Pide un valor para cada columna de X y devuelve una tabla de UNA fila.
    Si el usuario pulsa Enter, usamos la mediana (un valor "normal").
    """
    print("\nEscribe un valor para cada columna (Enter = valor normal, la mediana).")
    print("estacion_num: 0 = Avda. Argentina, 1 = Avda. Constitución, 2 = Montevil")
    fila = {}
    for columna in X.columns:
        mediana = X[columna].median()
        # En columnas de números enteros (hora, mes, estacion_num) la mediana
        # puede salir 10.5, que no es una hora que exista. Tomamos el valor
        # real más cercano a la mediana.
        if pd.api.types.is_integer_dtype(X[columna]):
            valores = pd.Series(X[columna].unique())
            mediana = valores.iloc[(valores - mediana).abs().argmin()]
        while True:
            texto = input(f"   {columna} (Enter = {mediana:g}): ").strip()
            if texto == "":
                fila[columna] = mediana
                break
            try:
                # Aceptamos coma o punto como decimal
                fila[columna] = float(texto.replace(",", "."))
                break
            except ValueError:
                print("   Escribe un número, por favor.")
    # Creamos una tabla de una sola fila con las mismas columnas que X
    return pd.DataFrame([fila], columns=X.columns)


def quiere_predecir():
    respuesta = input("\n¿Quieres hacer una predicción con tus propios valores? (s/n): ")
    return respuesta.strip().lower() == "s"


def guardar_y_mostrar(nombre_archivo):
    os.makedirs(CARPETA_GRAFICOS, exist_ok=True)
    ruta = os.path.join(CARPETA_GRAFICOS, nombre_archivo)
    plt.tight_layout()
    plt.savefig(ruta, dpi=120)
    print(f"📊 Gráfico guardado en {ruta}  (cierra la ventana para seguir)")
    plt.show()
    plt.close()
