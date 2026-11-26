# Proyecto 3 · Redes neuronales con Keras
### Calidad del aire en Gijón

Tercero de tres proyectos independientes. Hacemos **lo mismo que en el proyecto 2** (regresión y clasificación) pero con **redes neuronales**, para poder comparar. Usa el CSV limpio, que ya viene en `datos/`.

---

## 1. Qué vas a aprender

- Qué es una **red neuronal**: neuronas, capas, pesos y activación.
- Construir una red con **Keras** en pocas líneas.
- Por qué hay que **escalar** los datos.
- Leer una **curva de pérdida** y reconocer el **sobreajuste**.
- Que **más grande no siempre es mejor**: comparamos una red pequeña y una grande.
- Que una red en clasificación da **probabilidades**, no solo una respuesta.

---

## 2. Qué hay en la carpeta

```
proyecto3_redes/
├── main.py               ← EJECUTA ESTE. Solo tiene el menú
├── carga.py              ← Opción 1: leer el CSV limpio
├── redes.py              ← LO IMPORTANTE: cómo se construye y entrena una red
├── red_regresion.py      ← Opción 2: predecir el NO2 (u otra columna)
├── red_clasificacion.py  ← Opción 3: predecir la calidad
├── metricas.py           ← Métricas y gráficos (igual que en el proyecto 2)
├── utilidades.py         ← Funciones comunes (igual que en el proyecto 2)
├── requirements.txt
├── datos/
│   └── calidad_aire_gijon_limpio.csv
└── graficos/
```

```
1. Cargar el CSV limpio
2. Red neuronal de regresión      (predecir un número)
3. Red neuronal de clasificación  (predecir la calidad)
0. Salir
```

---

## 3. Instalación

Igual que los otros, abriendo la carpeta `proyecto3_redes`. El `requirements.txt` instala además **TensorFlow** (que incluye Keras). **Tarda varios minutos** y ocupa bastante: conviene instalarlo antes de la clase.

> TensorFlow funciona con Python 3.10 a 3.13 en Windows. Si da problemas al instalar, comprobad la versión de Python con `python --version`.

---

## 4. Las dos redes

```
Red pequeña:   entrada → [8 neuronas] → salida
Red grande:    entrada → [32 neuronas] → [16 neuronas] → salida
```

- **Entrada:** una neurona por columna (mes, hora, estación, temperatura…).
- **Capas ocultas:** activación **ReLU**.
- **Salida en regresión:** 1 neurona, sin activación (da el número).
- **Salida en clasificación:** 3 neuronas con **softmax** (da la probabilidad de Buena, Regular y Mala).

El código que construye la red (en `redes.py`) es solo esto:

```python
red = keras.Sequential()
red.add(keras.Input(shape=(n_entradas,)))
red.add(layers.Dense(32, activation="relu"))
red.add(layers.Dense(16, activation="relu"))
red.add(layers.Dense(1))                       # regresión
red.compile(optimizer="adam", loss="mse", metrics=["mae"])
red.fit(X_entreno, y_entreno, epochs=50, batch_size=32, validation_split=0.2)
```

`red.summary()` enseña cuántos **parámetros** (pesos) tiene que aprender cada red. Buena pregunta para clase: ¿por qué la red grande tiene tantos más?

---

## 5. Guion de clase

| Paso | Menú | Qué hacer y qué observar |
|---|---|---|
| 1 | `1` | Cargar (Enter). |
| 2 | `2` | **Regresión del NO2** quitando `PM10`. Leer el `summary()` de cada red: capas y número de parámetros. |
| 3 | — | Mirar la **gráfica de pérdida**: las dos curvas (entrenamiento y validación) deberían bajar juntas. ¿Se separan en algún momento? |
| 4 | — | Ver el examen: ¿qué red gana? Comparar el R² con el **Random Forest del proyecto 2** (≈ 0,74 quitando PM10). |
| 5 | — | Responder `s` y predecir: hora `18`, estacion_num `1`, viento `0,5` (resto Enter) → NO2 alto. Y de madrugada (hora `3`) → NO2 bajo. |
| 6 | `3` | **Clasificación** sin quitar nada: casi el 100 %… otra vez **trampa**. |
| 7 | `3` | Repetir quitando `NO2,PM10`. Mirar la matriz de confusión y comparar con el Random Forest del proyecto 2 (exactitud ≈ 0,76). |
| 8 | — | Predecir y mirar la **seguridad** y las barras de probabilidad: `Mala (seguridad: 85 %)`. ¿Cuándo duda la red entre dos categorías? |

### Resultados orientativos

Las redes tienen una parte de azar, así que los números cambian un poco según el ordenador. Lo normal es:
- **Regresión del NO2 sin PM10:** la red grande queda cerca del Random Forest (R² ≈ 0,7) y la pequeña algo por debajo.
- **Clasificación sin NO2 ni PM10:** exactitud parecida al Random Forest (≈ 0,75).

**Conclusión para clase:** con datos de tabla como estos, una red neuronal no gana claramente a un Random Forest, y es más lenta y difícil de explicar. Las redes brillan con imágenes, sonido o texto.

---

## 6. Chuleta de conceptos

- **Neurona:** multiplica cada entrada por un peso, las suma y aplica una activación.
- **Capa Dense:** cada neurona está conectada con todas las de la capa anterior.
- **ReLU:** si el número es negativo lo convierte en 0. Permite aprender relaciones que no son rectas.
- **Softmax:** convierte la salida en probabilidades que suman 100 %.
- **Pérdida (loss):** cuánto se equivoca la red. Entrenar = hacerla bajar. En regresión `mse`, en clasificación `sparse_categorical_crossentropy`.
- **Adam:** el optimizador, la receta para corregir los pesos poco a poco.
- **Epoch:** una vuelta completa a los datos de entrenamiento (aquí 50).
- **Batch:** cuántas filas mira la red antes de corregir los pesos (aquí 32).
- **Validación:** un 20 % del entrenamiento que la red no usa para aprender, solo para vigilar.
- **Sobreajuste:** la curva de entrenamiento baja pero la de validación sube → la red memoriza en vez de aprender.
- **Escalar:** las redes aprenden mal si las columnas tienen escalas muy distintas. El escalador se ajusta **solo con el entrenamiento** y los valores nuevos se escalan igual.
- **Semilla (`set_random_seed`):** hace que la red empiece igual cada vez, para que los resultados se puedan repetir.

---

## 7. Ejercicios para los alumnos

1. **Fácil.** Cambia `EPOCHS = 50` por 10 y por 200 en `redes.py`. ¿Qué pasa con la curva de pérdida? ¿Aparece sobreajuste con 200?
2. **Fácil.** Añade una **tercera red** a `ARQUITECTURAS`: `"Red enorme": [128, 64, 32]`. ¿Gana?
3. **Medio.** Quita el escalado (usa `X_entreno` en lugar de `X_entreno_esc`). ¿Cuánto empeora?
4. **Medio.** Cambia `activation="relu"` por `"sigmoid"`. ¿Cambia algo?
5. **Medio.** Añade `layers.Dropout(0.2)` después de cada capa oculta. ¿Ayuda contra el sobreajuste?
6. **Difícil.** Añade `keras.callbacks.EarlyStopping(patience=5, restore_best_weights=True)` al `fit` para que pare solo cuando la validación deja de mejorar.

---

## 8. Problemas típicos

| Problema | Solución |
|---|---|
| `No module named 'tensorflow'` | No está activo el entorno o no terminó la instalación. Repetir `python -m pip install -r requirements.txt`. |
| La instalación de TensorFlow falla | Comprobar que Python es 3.10–3.13 de 64 bits. |
| Salen mensajes raros en rojo al arrancar | Son avisos de TensorFlow, no errores. El programa sigue. |
| Tarda mucho en entrenar | Son 2 redes × 50 epochs. Unos segundos por red es normal; en ordenadores viejos, hasta un minuto. |
| Cada vez sale un número un poco distinto | Normal en redes neuronales. La semilla lo reduce pero no siempre lo elimina del todo. |
