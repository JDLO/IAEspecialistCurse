# =====================================================
#  UTILIDADES: funciones que usan varios archivos
# =====================================================
import os
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.model_selection import train_test_split


def pedir_columna(datos, pregunta, por_defecto):
    """Pregunta el nombre de una columna. Si pulsas Enter, usa la de por defecto."""
    print("Columnas:", ", ".join(datos.columns))
    columna = input(f"{pregunta} (Enter = {por_defecto}): ")
    if columna == "":
        columna = por_defecto
    while columna not in datos.columns:
        columna = input("Esa columna no existe. Escríbela igual que en la lista: ")
    return columna


def preparar_datos(datos, objetivo):
    """Separa los datos en X (lo que usamos para predecir) e y (lo que queremos predecir)
    y los divide en entrenamiento (80 %) y prueba (20 %)."""
    print(f"Vamos a predecir: {objetivo}")
    quitar = input("¿Alguna columna que NO quieras usar? Sepáralas con comas (Enter = ninguna): ")

    # X = todas las columnas numéricas menos el objetivo y las que has quitado
    columnas_quitar = [objetivo] + [c.strip() for c in quitar.split(",") if c.strip() != ""]
    X = datos.select_dtypes("number").drop(columns=columnas_quitar, errors="ignore")
    y = datos[objetivo]
    print("Columnas que se usan para predecir:", ", ".join(X.columns))

    # random_state=42 hace que la división sea siempre la misma (para poder comparar)
    return train_test_split(X, y, test_size=0.2, random_state=42)


def pedir_valores(X):
    """Pide un valor para cada columna que usa el modelo.
    Si pulsas Enter, se usa la mediana (un valor normal) de esa columna."""
    print()
    print("Escribe un valor para cada columna (Enter = valor normal):")
    fila = {}
    for columna in X.columns:
        mediana = round(X[columna].median(), 1)
        texto = input(f"  {columna} (entre {X[columna].min():g} y {X[columna].max():g}, Enter = {mediana:g}): ")
        if texto == "":
            fila[columna] = mediana
        else:
            fila[columna] = float(texto.replace(",", "."))   # admite 12,5 y 12.5
    # Devolvemos una tabla de 1 fila con las mismas columnas que usó el modelo
    return pd.DataFrame([fila])


def quiere_predecir():
    """Pregunta si quieres hacer una predicción. Devuelve True o False."""
    respuesta = input("¿Quieres hacer una predicción con tus propios valores? (s/n): ")
    return respuesta.lower() == "s"


def predecir_con_mis_valores(modelo, X, objetivo):
    """Usa un modelo de scikit-learn ya entrenado para predecir con valores escritos a mano."""
    while quiere_predecir():
        fila = pedir_valores(X)
        resultado = modelo.predict(fila)[0]
        if isinstance(resultado, str):
            print(f">>> Predicción de {objetivo}: {resultado}")
        else:
            print(f">>> Predicción de {objetivo}: {resultado:.1f}")
        print()


def mostrar_grafico(nombre):
    """Guarda el gráfico en la carpeta graficos/ y lo enseña en pantalla."""
    os.makedirs("graficos", exist_ok=True)
    plt.tight_layout()
    plt.savefig(f"graficos/{nombre}.png")
    print(f"Gráfico guardado en graficos/{nombre}.png  (cierra la ventana para seguir)")
    plt.show()
    plt.close()
