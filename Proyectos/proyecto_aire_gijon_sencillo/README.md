# Proyecto final (versión sencilla): calidad del aire en Gijón

Programa de consola en Python con un **menú principal**:

```
1. Cargar el CSV
2. Describir los datos
3. Limpiar los datos
4. Gráficos
5. Machine Learning   → Regresión · Clasificación · Clustering
6. Redes neuronales   → Regresión · Clasificación
0. Salir
```

---

## 1. Qué hay en la carpeta

```
proyecto_aire_gijon_sencillo/
├── main.py              ← EJECUTA ESTE. Solo tiene el menú principal
├── carga.py             ← Opción 1: leer el CSV
├── exploracion.py       ← Opción 2: describir los datos
├── limpieza.py          ← Opción 3: limpiar los datos
├── graficos.py          ← Opción 4: histograma, NO2 por hora, correlación
├── menu_ml.py           ← Opción 5: submenú de Machine Learning
│   ├── ml_regresion.py      Regresión Lineal y Random Forest
│   ├── ml_clasificacion.py  Árbol de decisión y Random Forest
│   └── ml_clustering.py     KMeans + método del codo
├── menu_redes.py        ← Opción 6: submenú de redes neuronales
│   └── redes.py             Dos redes (pequeña y grande) para regresión y clasificación
├── metricas.py          ← Calcula y enseña las métricas
├── utilidades.py        ← Funciones comunes (pedir columna, dividir datos, guardar gráficos)
├── requirements.txt     ← Librerías que hay que instalar
├── datos/
│   └── calidad_aire_gijon.csv
└── graficos/            ← Aquí se guardan los gráficos (se crea sola)
```

**Idea clave:** `main.py` no hace cálculos, solo llama a funciones de otros archivos. Cada archivo hace una sola cosa.

---

## 2. El CSV

`datos/calidad_aire_gijon.csv`: **8.884 filas y 10 columnas**. Son datos de 2024, cada 3 horas, de 3 estaciones: Avda. Constitución (tráfico), Avda. Argentina (zona industrial) y Montevil (barrio tranquilo).

| Columna | Qué es |
|---|---|
| `fecha`, `hora` | día (dd/mm/aaaa) y hora (0, 3, 6 … 21) |
| `estacion` | nombre de la estación |
| `temperatura`, `viento`, `lluvia` | °C, m/s y mm |
| `NO2`, `PM10`, `O3` | contaminantes (µg/m³) |
| `calidad` | Buena / Regular / Mala (se calcula con el NO2 y el PM10) |

> ⚠️ **Los datos son simulados**, no son mediciones reales, pero se comportan como las de verdad: más NO2 en las horas punta y en la estación de tráfico, menos contaminación con viento y lluvia, y más ozono con calor.
>
> Vienen **sucios a propósito**: decimales con coma (`12,5`), textos `n/d` y `--`, huecos vacíos y 100 filas repetidas.

---

## 3. Instalación (una sola vez)

1. Instalar **Python 3.13** (o 3.12) marcando **"Add python.exe to PATH"**.
2. Instalar **VS Code** y su extensión **Python**.
3. `Archivo → Abrir carpeta…` → `proyecto_aire_gijon_sencillo`.
4. **Ver → Paleta de comandos…** (o `Ctrl + Shift + P`) → **Python: Crear entorno** → **Venv** → elegir Python → marcar `requirements.txt`. Tarda unos minutos, sobre todo por TensorFlow.
   - Si no aparece esa opción, hacedlo en la terminal (**Terminal → Nueva terminal**), copiando y pegando:
     ```
     py -3.13 -m venv .venv
     .venv\Scripts\activate
     python -m pip install -r requirements.txt
     ```
5. Ejecutar `main.py` con el botón ▶ o escribiendo `python main.py` en la terminal.

Cuando sale un gráfico, **el programa espera a que cierres la ventana**. Todos los gráficos se guardan también en `graficos/`.

---

## 4. Guion de clase

| Paso | Menú | Qué hacer y qué observar |
|---|---|---|
| 1 | `1` | Cargar el CSV (Enter). 8.884 filas y 10 columnas. |
| 2 | `2` | Describir: **casi todas las columnas son texto** (`str`), hay vacíos y 100 filas repetidas. |
| 3 | `4` | Intentar un gráfico: no deja, porque no hay números. |
| 4 | `3` | Limpiar. Leer los 5 pasos que va haciendo. |
| 5 | `2` | Describir otra vez: ahora son números, no hay vacíos ni repetidas. |
| 6 | `4` → `1` | Histograma del NO2: muchos valores bajos y pocos muy altos. |
| 7 | `4` → `2` | NO2 por hora: se ven las **horas punta** (6, 9 y 18 h). |
| 8 | `4` → `3` | Correlación: ¿qué baja cuando sube el viento? ¿Qué va con la temperatura? |
| 9 | `5` → `1` | **Regresión** del NO2 (Enter, Enter). Comparar Lineal y Random Forest: el programa dice cuál es el mejor. Responder `s` y **predecir el NO2** con valores propios (ver abajo). Repetir quitando `hora`: ¿cuánto empeora? |
| 10 | `5` → `2` | **Clasificación** de `calidad` sin quitar nada: ¡acierta el 99 %! ¿Por qué es **trampa**? Repetir quitando `NO2,PM10`. |
| 11 | `5` → `3` | **Clustering**: mirar el codo, elegir 3 grupos y ponerle nombre a cada grupo con la tabla de medias. |
| 12 | `6` → `1` y `2` | Lo mismo con **redes neuronales**: se entrenan una red pequeña y una grande, y el programa elige la mejor. Mirar la gráfica de pérdida y hacer una predicción. ¿Gana la red o el Random Forest? |

### Hacer una predicción con tus valores

Después de cada regresión o clasificación (en ML y en redes), el programa indica **el mejor modelo** (el de R² o F1 más alto) y pregunta:

```
¿Quieres hacer una predicción con tus propios valores? (s/n):
```

Si respondes `s`, pide un valor para cada columna. **Enter** usa un valor normal (la mediana). Para `estacion_num`: 0 = Avda. Argentina, 1 = Avda. Constitución, 2 = Montevil (lo indica también la limpieza).

Ejemplos para probar en clase con el NO2:
- **Hora punta, sin viento, en Constitución:** hora `18`, viento `0,5`, estacion_num `1` (resto con Enter) → NO2 alto.
- **De madrugada:** hora `3` (resto con Enter) → NO2 bajo.

Con la calidad se ve además la **seguridad** de la red, por ejemplo `Mala (seguridad: 85 %)`.

### Resultados orientativos

- Regresión de NO2: Lineal R² ≈ 0,30 · **Random Forest R² ≈ 0,81**. Quitando `hora`, el Random Forest baja a R² ≈ 0,65.
- Clasificación de `calidad`: sin quitar nada, exactitud ≈ 0,99 (trampa). Quitando `NO2,PM10`: Árbol ≈ 0,77 · **Random Forest ≈ 0,81**.
- Clustering con 3 grupos: (1) mucha contaminación y poco viento, (2) calor y mucho ozono, (3) frío y aire limpio.

---

## 5. Chuleta de conceptos

- **Entrenamiento / prueba (80 % / 20 %):** el modelo aprende con el 80 % y se le pone "examen" con el 20 % que no ha visto.
- **MAE:** cuánto se equivoca de media. Cuanto menos, mejor.
- **R²:** de 0 a 1. Cuanto más cerca de 1, mejor.
- **Exactitud:** porcentaje de aciertos. **F1:** parecido, pero tiene en cuenta las categorías con pocos casos.
- **Matriz de confusión:** filas = lo real, columnas = lo que dice el modelo. Lo bueno es la diagonal.
- **Hacer trampa (fuga de datos):** si usamos para predecir una columna que ya contiene la respuesta (la calidad se calcula con NO2 y PM10), el modelo saca nota perfecta pero no ha aprendido nada.
- **Clustering:** no hay respuesta correcta. El ordenador hace los grupos y nosotros los interpretamos.
- **Red neuronal:** se entrenan dos, una pequeña (`entrada → 8 → salida`) y una grande (`entrada → 32 → 16 → salida`). Más grande no siempre es mejor: por eso se comparan. **Epoch** = una vuelta completa a los datos. Si la curva de validación sube mientras la de entrenamiento baja, hay **sobreajuste**.

---

## 6. Problemas típicos

| Problema | Solución |
|---|---|
| `No module named 'pandas'` (u otra librería) | No está activo el entorno: `Ctrl+Shift+P` → **Python: Select Interpreter** → el que pone `.venv`. |
| "No encuentro el archivo" | Hay que ejecutar el programa desde la carpeta del proyecto (la que tiene `main.py`). |
| El programa "se queda parado" | Está esperando a que cierres la ventana del gráfico. |
| "Todavía no hay columnas numéricas" | Falta limpiar los datos (opción 3). |
| `python` no se reconoce | Probar `py main.py`. |
| "La ejecución de scripts está deshabilitada" al activar `.venv` | Ejecutar una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y responder `S`. |
| Aparece `>>>` en la terminal | Estáis dentro de Python. Escribid `exit()` para volver a la terminal. |
