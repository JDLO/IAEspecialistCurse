# =====================================================
#  CLUSTERING: hacer GRUPOS de mediciones parecidas
#  Modelo: KMeans (el ordenador busca los grupos solo, sin respuesta correcta)
# =====================================================
import matplotlib.pyplot as plt
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import utilidades

# Columnas que usamos para hacer los grupos
COLUMNAS = ["temperatura", "viento", "lluvia", "NO2", "PM10", "O3"]


def clustering(datos):
    X = datos[COLUMNAS]

    # Escalar: pone todas las columnas en la misma escala para que ninguna pese más
    X_escalado = StandardScaler().fit_transform(X)

    # Método del codo: probamos de 1 a 8 grupos y vemos dónde la curva "se dobla"
    errores = []
    for k in range(1, 9):
        modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
        modelo.fit(X_escalado)
        errores.append(modelo.inertia_)
    plt.plot(range(1, 9), errores, marker="o")
    plt.title("Método del codo")
    plt.xlabel("Número de grupos (k)")
    plt.ylabel("Error (inercia)")
    utilidades.mostrar_grafico("codo")

    k = input("¿Cuántos grupos quieres? (Enter = 3): ")
    k = 3 if k == "" else int(k)

    modelo = KMeans(n_clusters=k, random_state=42, n_init=10)
    grupos = modelo.fit_predict(X_escalado)

    # Tabla con la media de cada columna en cada grupo: ¡hay que interpretarla!
    resumen = X.copy()
    resumen["grupo"] = grupos
    print()
    print("Media de cada columna en cada grupo:")
    print(resumen.groupby("grupo").mean().round(1))
    print()
    print("Mediciones en cada grupo:")
    print(resumen["grupo"].value_counts().sort_index())

    # Gráfico de puntos: NO2 frente a PM10, cada grupo de un color
    plt.scatter(X["NO2"], X["PM10"], c=grupos, s=5, cmap="viridis")
    plt.title(f"KMeans con {k} grupos")
    plt.xlabel("NO2")
    plt.ylabel("PM10")
    utilidades.mostrar_grafico("clustering")
