"""
ml_clustering.py · Hacer GRUPOS
================================

Aquí NO hay respuesta correcta. Le damos al ordenador los datos y le pedimos:
"Junta en grupos las mediciones que se parecen".
Luego NOSOTROS miramos los grupos y les ponemos nombre.

Usamos KMEANS:
    1. Elige K puntos al azar (los "centros").
    2. Cada medición se va con el centro más cercano.
    3. Mueve cada centro al medio de su grupo.
    4. Repite 2 y 3 hasta que los grupos no cambian.

¿Cuántos grupos (K)? → MÉTODO DEL CODO
    Probamos K = 1, 2, 3... y medimos la "inercia" (lo lejos que están los
    puntos de su centro). Siempre baja, pero llega un momento en que deja de
    bajar mucho: ese "codo" es un buen número de grupos.

ESCALAR LOS DATOS (muy importante en KMeans)
    KMeans mide distancias. El NO2 va de 0 a 200 y el viento de 0 a 20:
    sin escalar, el NO2 "pesaría" mucho más. StandardScaler pone todas las
    columnas en la misma escala (media 0 y desviación 1).
"""

import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

from utilidades import guardar_y_mostrar

# Usamos solo columnas de tiempo meteorológico y contaminación
COLUMNAS = ["temperatura", "viento", "lluvia", "NO2", "PM10", "O3"]


def metodo_del_codo(X_escalado):
    print("\nCalculo la inercia para K = 1 a 10 (tarda unos segundos)...")
    inercias = []
    for k in range(1, 11):
        modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
        modelo.fit(X_escalado)
        inercias.append(modelo.inertia_)

    plt.figure(figsize=(8, 5))
    plt.plot(range(1, 11), inercias, marker="o")
    plt.xticks(range(1, 11))
    plt.xlabel("Número de grupos (K)")
    plt.ylabel("Inercia")
    plt.title("Método del codo")
    plt.grid(alpha=0.3)
    guardar_y_mostrar("codo.png")
    print("   Busca el 'codo': el punto donde la línea deja de bajar tanto.")


def clustering(datos):
    print("\n" + "=" * 50)
    print("  CLUSTERING con KMeans")
    print("=" * 50)
    print(f"Columnas que uso: {', '.join(COLUMNAS)}")

    X = datos[COLUMNAS]

    # Escalar: fit_transform aprende la escala Y la aplica
    escalador = StandardScaler()
    X_escalado = escalador.fit_transform(X)

    metodo_del_codo(X_escalado)

    # El usuario elige K después de mirar el codo
    texto = input("\n¿Cuántos grupos quieres? (Enter = 3): ").strip()
    k = int(texto) if texto.isdigit() and int(texto) >= 2 else 3

    modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
    grupos = modelo.fit_predict(X_escalado)    # a cada fila le toca un grupo: 0, 1, 2...

    # Añadimos el grupo a una copia de la tabla para poder analizarla
    resultado = datos.copy()
    resultado["grupo"] = grupos

    print(f"\nCuántas mediciones hay en cada grupo:")
    print(resultado["grupo"].value_counts().sort_index().to_string())

    print("\nMEDIA de cada columna en cada grupo (¡aquí está la clave!):")
    print(resultado.groupby("grupo")[COLUMNAS].mean().round(1))

    print("\nY la calidad del aire que hay en cada grupo (en %):")
    tabla = (resultado.groupby("grupo")["calidad"].value_counts(normalize=True) * 100).round(0)
    print(tabla.unstack().fillna(0))

    print("\n💡 Tarea: mira las medias y ponle un NOMBRE a cada grupo.")
    print("   Ejemplo: 'mucha contaminación y poco viento', 'calor y ozono'...")

    # Gráfico: dos columnas, coloreando cada punto según su grupo
    plt.figure(figsize=(8, 5))
    dispersion = plt.scatter(resultado["viento"], resultado["NO2"], c=grupos,
                             cmap="viridis", s=6, alpha=0.5)
    plt.legend(*dispersion.legend_elements(), title="Grupo")
    plt.xlabel("viento")
    plt.ylabel("NO2")
    plt.title(f"KMeans con {k} grupos (viento frente a NO2)")
    guardar_y_mostrar(f"clustering_{k}_grupos.png")
