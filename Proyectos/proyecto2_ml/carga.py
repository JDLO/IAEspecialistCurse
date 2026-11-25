"""
carga.py · Leer el CSV limpio
==============================

Este proyecto NO limpia datos: eso se hizo en el proyecto 1.
Aquí leemos directamente el CSV limpio, que ya tiene números de verdad.
"""

import os
import pandas as pd

RUTA_POR_DEFECTO = os.path.join("datos", "calidad_aire_gijon_limpio.csv")


def cargar_csv():
    print(f"\nRuta del CSV limpio (Enter = {RUTA_POR_DEFECTO})")
    ruta = input("> ").strip() or RUTA_POR_DEFECTO
    try:
        datos = pd.read_csv(ruta, encoding="utf-8")
    except FileNotFoundError:
        print(f"❌ No encuentro el archivo '{ruta}'.")
        print("   ¿Estás ejecutando el programa desde la carpeta del proyecto?")
        return None

    # Comprobación de seguridad: ¿de verdad está limpio?
    if not pd.api.types.is_numeric_dtype(datos["NO2"]) or datos.isna().any().any():
        print("⚠️  Este CSV no parece limpio (hay texto en columnas de números o huecos).")
        print("   Usa el CSV que genera el proyecto 1 con la opción 5.")
        return None

    print(f"✅ CSV cargado: {datos.shape[0]} filas y {datos.shape[1]} columnas.")
    print("\nColumnas:", ", ".join(datos.columns))
    print("Recuerda: estacion_num → 0 = Avda. Argentina, 1 = Avda. Constitución, 2 = Montevil")
    return datos
