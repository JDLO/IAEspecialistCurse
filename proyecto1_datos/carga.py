"""
carga.py · Leer y guardar archivos CSV
=======================================

Un CSV ("valores separados por comas") es una tabla guardada como texto:
la primera línea tiene los nombres de las columnas y cada línea siguiente
es una fila. Lo podéis abrir con el Bloc de notas para verlo.

Usamos la librería pandas, que convierte el CSV en un "DataFrame"
(una tabla con filas y columnas, como una hoja de Excel).
"""

import os            # para trabajar con rutas de carpetas y archivos
import pandas as pd  # "pd" es el apodo que todo el mundo usa para pandas

RUTA_POR_DEFECTO = os.path.join("datos", "calidad_aire_gijon.csv")
RUTA_LIMPIO = os.path.join("datos", "calidad_aire_gijon_limpio.csv")


def cargar_csv():
    """Pide la ruta del CSV, lo lee y devuelve la tabla (o None si falla)."""
    print(f"\nRuta del CSV (Enter = {RUTA_POR_DEFECTO})")
    ruta = input("> ").strip() or RUTA_POR_DEFECTO
    # "or" aquí significa: si el usuario no escribe nada, usa la ruta por defecto.

    # try / except: "intenta hacer esto; si da error, haz lo otro en vez de romperte".
    try:
        # dtype=str → leemos TODO como texto, tal cual viene en el archivo.
        # Así veremos los datos "sucios" como son de verdad y los limpiaremos nosotros.
        # keep_default_na=False → no convierte los huecos en vacío automáticamente:
        # queremos ver nosotros qué hay escrito en cada celda.
        datos = pd.read_csv(ruta, dtype=str, keep_default_na=False, encoding="utf-8")
    except FileNotFoundError:
        print(f"❌ No encuentro el archivo '{ruta}'.")
        print("   ¿Estás ejecutando el programa desde la carpeta del proyecto?")
        return None

    print(f"✅ CSV cargado: {datos.shape[0]} filas y {datos.shape[1]} columnas.")
    # .shape devuelve (número de filas, número de columnas)
    print("\nAsí son las 5 primeras filas:")
    print(datos.head())        # .head() enseña las primeras filas
    return datos


def guardar_csv(datos):
    """Guarda la tabla limpia en un CSV nuevo para usarla en los proyectos 2 y 3."""
    # Comprobamos que de verdad está limpia: la columna NO2 tiene que ser numérica.
    if not pd.api.types.is_numeric_dtype(datos["NO2"]):
        print("⚠️  Los datos todavía no están limpios. Usa antes la opción 3.")
        return

    print(f"\nRuta donde guardar (Enter = {RUTA_LIMPIO})")
    ruta = input("> ").strip() or RUTA_LIMPIO

    # index=False → no guardamos la columna de números de fila (0, 1, 2...)
    datos.to_csv(ruta, index=False, encoding="utf-8")
    print(f"✅ Guardado en '{ruta}' ({datos.shape[0]} filas, {datos.shape[1]} columnas).")
    print("   Este archivo es el que usan los proyectos 2 (ML) y 3 (redes).")
