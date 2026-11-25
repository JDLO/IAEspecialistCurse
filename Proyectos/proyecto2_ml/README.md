# Proyecto 2 · Machine Learning con scikit-learn
### Calidad del aire en Gijón

Segundo de tres proyectos independientes. Aquí **no se limpia nada**: partimos del CSV limpio que sale del proyecto 1 (ya viene incluido en `datos/` por si alguien no lo tiene).

---

## 1. Qué vas a aprender

Los **tres tipos de problema** clásicos del Machine Learning:

| Tipo | Pregunta | Respuesta | Modelos que comparamos |
|---|---|---|---|
| **Regresión** | ¿Cuánto NO2 habrá? | Un **número** | Regresión Lineal · Random Forest |
| **Clasificación** | ¿La calidad será Buena, Regular o Mala? | Una **categoría** | Árbol de decisión · Random Forest |
| **Clustering** | ¿Qué tipos de situaciones hay? | **Grupos** (no hay respuesta correcta) | KMeans |

Y además:
- Separar datos de **entrenamiento y prueba**.
- Medir lo bueno que es un modelo con **métricas**.
- Detectar cuándo un modelo **hace trampa** (fuga de datos).
- Usar el modelo para **predecir con valores inventados**.

---

## 2. Qué hay en la carpeta

```
proyecto2_ml/
├── main.py              ← EJECUTA ESTE. Solo tiene el menú
├── carga.py             ← Opción 1: leer el CSV limpio
├── ml_regresion.py      ← Opción 2: Regresión Lineal y Random Forest
├── ml_clasificacion.py  ← Opción 3: Árbol de decisión y Random Forest
├── ml_clustering.py     ← Opción 4: KMeans + método del codo
├── metricas.py          ← Calcula y dibuja las métricas
├── utilidades.py        ← Elegir columnas, dividir datos, pedir valores, guardar gráficos
├── requirements.txt
├── datos/
│   └── calidad_aire_gijon_limpio.csv
└── graficos/            ← se crea sola
```

```
1. Cargar el CSV limpio
2. Regresión      (predecir un número)
3. Clasificación  (predecir la calidad del aire)
4. Clustering     (hacer grupos)
0. Salir
```

### Columnas del CSV limpio

`fecha`, `mes`, `hora`, `estacion`, `estacion_num`, `temperatura`, `viento`, `lluvia`, `NO2`, `PM10`, `O3`, `calidad`

Para predecir **nunca** se usan `fecha`, `estacion` ni `calidad` (son texto). Por eso existen `mes` y `estacion_num` (0 = Avda. Argentina, 1 = Avda. Constitución, 2 = Montevil).

---

## 3. Instalación

Igual que el proyecto 1, abriendo la carpeta `proyecto2_ml`. El `requirements.txt` instala **pandas, matplotlib y scikit-learn**.

---

## 4. La receta de scikit-learn (siempre igual)

```python
X = datos[columnas_pista]           # 1. Las pistas
y = datos["NO2"]                    #    y la respuesta
X_entreno, X_prueba, y_entreno, y_prueba = train_test_split(X, y, test_size=0.2)   # 2. Dividir
modelo = RandomForestRegressor()    # 3. Crear el modelo
modelo.fit(X_entreno, y_entreno)    # 4. APRENDER
y_predicho = modelo.predict(X_prueba)   # 5. EXAMEN
r2_score(y_prueba, y_predicho)      # 6. NOTA
```

Si los alumnos entienden estas 6 líneas, entienden el proyecto. Todo lo demás es menú y explicaciones.

---

## 5. Guion de clase

| Paso | Menú | Qué hacer y qué observar |
|---|---|---|
| 1 | `1` | Cargar (Enter). 8.784 filas, 12 columnas. |
| 2 | `2` | **Regresión del NO2** (Enter, Enter). Lineal R² ≈ 0,67 · **Random Forest R² ≈ 0,77**. Mirar el gráfico real-frente-a-predicho y la **importancia de las columnas**: el PM10 se lleva el 63 %. |
| 3 | `2` | Repetir quitando `PM10`. El Random Forest apenas baja (≈ 0,74) pero la Lineal cae a ≈ 0,52. ¿Por qué el Random Forest aguanta mejor? Ahora la importancia se reparte entre hora, viento, estación… |
| 4 | — | Con esa misma regresión, responder `s` y **predecir** (ver ejemplos abajo). |
| 5 | `2` | Quitar `PM10,hora`. El Random Forest baja a ≈ 0,60. **La hora importa mucho.** |
| 6 | `3` | **Clasificación** sin quitar nada: ¡acierta el **99 %**! El programa avisa… ¿por qué es **trampa**? |
| 7 | `3` | Repetir quitando `NO2,PM10`. Árbol ≈ 0,71 · **Random Forest ≈ 0,76** de exactitud (F1 ≈ 0,64 y 0,70). Mirar la matriz de confusión: ¿con qué se confunde más? |
| 8 | `4` | **Clustering.** Mirar el codo, elegir 3 grupos y **ponerle nombre** a cada grupo con la tabla de medias. |

### Hacer una predicción con tus valores

Después de cada regresión o clasificación el programa dice **cuál es el mejor modelo** y pregunta:

```
¿Quieres hacer una predicción con tus propios valores? (s/n):
```

Pide un valor para cada columna; **Enter** usa un valor normal (la mediana). Se puede escribir con coma o con punto.

Ejemplos (regresión del NO2 **quitando PM10**):
- **Hora punta, sin viento, en Constitución:** hora `18`, estacion_num `1`, viento `0,5` (resto Enter) → NO2 ≈ 87.
- **De madrugada:** hora `3` (resto Enter) → NO2 ≈ 23.

En clasificación además sale la **seguridad**, por ejemplo `Mala (seguridad: 75 %)`.

### El clustering con 3 grupos (lo que sale)

| Grupo | Temperatura | Viento | NO2 | O3 | Nombre que se le puede poner |
|---|---|---|---|---|---|
| A | 17,5 | 4,6 | 28 | 65 | **Calor, viento y ozono** |
| B | 9,9 | 3,2 | 31 | 41 | **Frío y aire bastante limpio** |
| C | 14,8 | 1,9 | 83 | 38 | **Mucha contaminación y poco viento** (66 % "Mala") |

(El número de cada grupo, 0, 1 o 2, puede cambiar: lo importante son las medias.)

---

## 6. Chuleta de conceptos

- **Entrenamiento / prueba (80 % / 20 %):** el modelo aprende con el 80 % y se le pone "examen" con el 20 % que no ha visto. Si lo examináramos con lo que ya ha visto, sería como dar el examen con las respuestas.
- **MAE:** cuánto se equivoca de media (en µg/m³). Cuanto menos, mejor.
- **R²:** de 0 a 1. Cuanto más cerca de 1, mejor.
- **Exactitud:** porcentaje de aciertos.
- **F1:** parecido, pero tiene en cuenta las categorías con pocos casos (aquí "Mala").
- **Matriz de confusión:** filas = lo real, columnas = lo que dice el modelo. Lo bueno es la diagonal.
- **Hacer trampa (fuga de datos):** si usamos una columna que ya contiene la respuesta (la calidad se calcula con NO2 y PM10), el modelo saca nota perfecta pero no ha aprendido nada útil: en la vida real, si ya sabes el NO2 y el PM10, no necesitas un modelo.
- **Importancia de columnas:** el Random Forest nos dice qué columnas le han servido más.
- **Clustering:** no hay respuesta correcta. El ordenador hace los grupos y nosotros los interpretamos.
- **Escalar (StandardScaler):** en KMeans es obligatorio, porque mide distancias y si no el NO2 (0–200) pesaría más que el viento (0–20).
- **Método del codo:** probar varios K y quedarse donde la curva deja de bajar mucho.

---

## 7. Ejercicios para los alumnos

1. **Fácil.** Predice el **O3** en vez del NO2. ¿Qué columna es la más importante? ¿Tiene sentido?
2. **Fácil.** Cambia `n_estimators=100` por 10 y por 300. ¿Cambia mucho el R²? ¿Y el tiempo?
3. **Medio.** Cambia `max_depth=5` del árbol por 2, 10 y `None`. ¿Qué pasa con la exactitud?
4. **Medio.** Añade un **tercer modelo** de regresión: `KNeighborsRegressor` (de `sklearn.neighbors`). ¿Hace falta escalar?
5. **Medio.** En clustering, prueba con 4 grupos. ¿Aparece algún grupo nuevo con sentido?
6. **Difícil.** Usa `test_size=0.5`. ¿Empeoran los modelos? ¿Por qué?

---

## 8. Problemas típicos

| Problema | Solución |
|---|---|
| `No module named 'sklearn'` | No está activo el entorno (`Python: Select Interpreter` → `.venv`). Ojo: se instala como `scikit-learn` pero se importa como `sklearn`. |
| "Este CSV no parece limpio" | Estás cargando el CSV sucio. Usa el que sale del proyecto 1 (opción 5). |
| El clustering tarda | El método del codo entrena 10 modelos. Es normal que tarde unos segundos. |
| El programa "se queda parado" | Está esperando a que cierres la ventana del gráfico. |
