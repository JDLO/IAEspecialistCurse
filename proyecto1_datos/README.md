# Proyecto 1 · Cargar, describir, limpiar y visualizar
### Calidad del aire en Gijón

Este es el **primero de tres proyectos independientes**:

| Proyecto | Qué hace | Necesita |
|---|---|---|
| **1 · Datos** (este) | Cargar el CSV sucio, describirlo, limpiarlo, hacer gráficos y guardar el CSV limpio | pandas, matplotlib |
| 2 · Machine Learning | Regresión, clasificación y clustering | El CSV limpio (ya viene incluido) |
| 3 · Redes neuronales | Redes pequeña y grande para regresión y clasificación | El CSV limpio (ya viene incluido) |

Cada proyecto funciona solo. Los proyectos 2 y 3 ya traen el CSV limpio en su carpeta `datos/`, pero lo ideal es que el alumno lo genere aquí (opción 5) y lo copie.

---

## 1. Qué vas a aprender

- Qué es un CSV y cómo se lee con **pandas**.
- Por qué hay que **mirar los datos** antes de usarlos.
- Los problemas típicos de unos datos reales: filas repetidas, comas decimales, textos como `n/d`, huecos.
- Cómo **limpiar** paso a paso sin estropear el archivo original.
- Hacer **gráficos** con matplotlib y sacar conclusiones de ellos.

---

## 2. Qué hay en la carpeta

```
proyecto1_datos/
├── main.py          ← EJECUTA ESTE. Solo tiene el menú
├── carga.py         ← Opción 1: leer el CSV · Opción 5: guardar el CSV limpio
├── exploracion.py   ← Opción 2: describir los datos
├── limpieza.py      ← Opción 3: limpiar en 5 pasos
├── graficos.py      ← Opción 4: submenú con 6 gráficos
├── requirements.txt ← Librerías que hay que instalar
├── datos/
│   └── calidad_aire_gijon.csv   ← el CSV SUCIO
└── graficos/        ← aquí se guardan los gráficos (se crea sola)
```

**Idea clave:** `main.py` no hace cálculos. Solo enseña el menú y llama a funciones de otros archivos. Cada archivo hace **una sola cosa**.

El menú:

```
1. Cargar el CSV
2. Describir los datos
3. Limpiar los datos
4. Gráficos
5. Guardar el CSV limpio
0. Salir
```

---

## 3. El CSV

`datos/calidad_aire_gijon.csv`: **8.884 filas y 10 columnas**. Datos de 2024, cada 3 horas, de 3 estaciones: Avda. Constitución (tráfico), Avda. Argentina (zona industrial) y Montevil (barrio tranquilo).

| Columna | Qué es |
|---|---|
| `fecha`, `hora` | día (dd/mm/aaaa) y hora (0, 3, 6 … 21) |
| `estacion` | nombre de la estación |
| `temperatura`, `viento`, `lluvia` | °C, m/s y mm |
| `NO2`, `PM10`, `O3` | contaminantes (µg/m³) |
| `calidad` | Buena / Regular / Mala (se calcula con el NO2 y el PM10) |

> ⚠️ **Los datos son simulados**, no son mediciones reales, pero se comportan como las de verdad: más NO2 en horas punta y en la estación de tráfico, menos contaminación con viento y lluvia, y más ozono con calor.
>
> Vienen **sucios a propósito**: decimales con coma (`12,5`), textos `n/d` y `--`, huecos vacíos y 100 filas repetidas.

**Actividad previa:** abrid el CSV con el Bloc de notas y buscad (`Ctrl + F`) `n/d`, `--` y `,`. ¿Qué problemas veis a simple vista?

---

## 4. Instalación (una sola vez)

1. Instalar **Python 3.12 o 3.13** marcando **"Add python.exe to PATH"**.
2. Instalar **VS Code** y su extensión **Python**.
3. `Archivo → Abrir carpeta…` → `proyecto1_datos`.
4. `Ctrl + Shift + P` → **Python: Crear entorno** → **Venv** → elegir Python → marcar `requirements.txt`.
   - Si no aparece, en **Terminal → Nueva terminal**:
     ```
     py -3.13 -m venv .venv
     .venv\Scripts\activate
     python -m pip install -r requirements.txt
*nota Opción 3: no usar PowerShell

En VS Code, abre el desplegable junto al + de la terminal y elige Command Prompt (cmd). Allí funciona directamente:

cmd
.venv\Scripts\activate.bat

     ```
5. Ejecutar `main.py` con el botón ▶ o con `python main.py`.

Cuando sale un gráfico, **el programa espera a que cierres la ventana**. Todos se guardan también en `graficos/`.

---

## 5. Guion de clase

| Paso | Menú | Qué hacer y qué observar |
|---|---|---|
| 1 | `2` | Intentar describir sin cargar: el programa avisa. ¿Por qué hace falta ese aviso? |
| 2 | `1` | Cargar el CSV (Enter). **8.884 filas y 10 columnas.** Mirar las 5 primeras filas: ya se ven `28,9` y `--`. |
| 3 | `2` | Describir. Fijarse en: **todas las columnas son texto**, hay unas 300 celdas raras por columna, **100 filas repetidas**, y no se puede hacer el resumen estadístico. |
| 4 | `4` | Intentar un gráfico: no deja, porque no hay números. |
| 5 | `3` | Limpiar. Leer en voz alta los **5 pasos** que va haciendo (ver abajo). |
| 6 | `2` | Describir otra vez. Ahora: **8.784 filas, 12 columnas**, números de verdad, 0 huecos, 0 repetidas y ya sale el resumen. ¿Por qué hay 2 columnas más? |
| 7 | `4` → `1` | Histograma del NO2: muchos valores bajos y pocos muy altos. **La media (≈41) está a la derecha de la mediana (≈34).** ¿Por qué? |
| 8 | `4` → `2` | NO2 por hora: se ven las **horas punta** (9 h y 18 h) y el mínimo a las 3 h. |
| 9 | `4` → `3` | NO2 por estación: Constitución > Argentina > Montevil. ¿Encaja con el tipo de zona? |
| 10 | `4` → `4` | O3 por mes (Enter): sube en verano. Repetir con `temperatura`. |
| 11 | `4` → `5` | Correlación (ver preguntas abajo). |
| 12 | `4` → `6` | Dispersión viento–NO2 (Enter, Enter): con mucho viento nunca hay NO2 alto. |
| 13 | `5` | Guardar el CSV limpio (Enter). Copiarlo a la carpeta `datos/` de los proyectos 2 y 3. |

### Los 5 pasos de la limpieza

| Paso | Qué hace | Por qué |
|---|---|---|
| 1 | Quita las filas repetidas | Contarían dos veces lo mismo |
| 2 | Cambia `,` por `.` y convierte a número (`n/d`, `--` y vacíos pasan a *NaN*) | Python solo entiende el punto decimal |
| 3 | Rellena los *NaN* con la **mediana** | La mediana no se deja engañar por valores muy altos |
| 4 | Crea `estacion_num`: 0 = Avda. Argentina, 1 = Avda. Constitución, 2 = Montevil | Los modelos solo entienden números |
| 5 | Crea `mes` a partir de la fecha | El mes sí le sirve a un modelo (verano/invierno) |

### Preguntas para la matriz de correlación

- ¿Qué **baja** cuando sube el viento? → NO2 y PM10 (≈ −0,45).
- ¿Qué va con la **temperatura**? → el ozono (≈ +0,63).
- ¿Qué dos contaminantes van más juntos? → NO2 y PM10 (≈ +0,78).
- ¿La lluvia limpia el aire? Un poco (≈ −0,1 / −0,2).
- **Correlación no es causa:** que dos cosas suban juntas no significa que una provoque la otra.

---

## 6. Chuleta de pandas usada en el proyecto

| Código | Qué hace |
|---|---|
| `pd.read_csv(ruta)` | Lee un CSV y lo convierte en tabla (DataFrame) |
| `datos.shape` | (filas, columnas) |
| `datos.head()` | Primeras 5 filas |
| `datos["NO2"]` | Una columna |
| `datos.dtypes` | Tipo de cada columna |
| `datos.isna().sum()` | Cuántos huecos hay |
| `datos.duplicated().sum()` | Cuántas filas repetidas |
| `datos.drop_duplicates()` | Quita las repetidas |
| `pd.to_numeric(..., errors="coerce")` | Texto → número (lo que no se puede, NaN) |
| `columna.fillna(valor)` | Rellena los huecos |
| `datos.describe()` | Resumen estadístico |
| `datos.groupby("hora")["NO2"].mean()` | Media del NO2 para cada hora |
| `datos.corr()` | Matriz de correlación |
| `datos.to_csv(ruta, index=False)` | Guarda la tabla en un CSV |

---

## 7. Ejercicios para los alumnos

1. **Fácil.** Añade al menú de gráficos un histograma del O3 en color verde.
2. **Fácil.** En la opción 2, enseña también cuántas filas hay de cada estación (`value_counts`).
3. **Medio.** En la limpieza, en vez de rellenar con la mediana, **borra** las filas con huecos (`dropna`). ¿Cuántas filas se pierden? ¿Qué opción es mejor?
4. **Medio.** Crea un gráfico de NO2 por hora con **una línea por estación**.
5. **Medio.** Añade un paso 6 a la limpieza: crear la columna `dia_semana` (`fechas.dt.dayofweek`). Haz un gráfico: ¿hay menos NO2 el fin de semana?
6. **Difícil.** Detecta valores imposibles (viento negativo, NO2 > 500…) y avisa en la opción 2.

---

## 8. Problemas típicos

| Problema | Solución |
|---|---|
| `No module named 'pandas'` | No está activo el entorno: `Ctrl+Shift+P` → **Python: Select Interpreter** → el que pone `.venv`. |
| "No encuentro el archivo" | Hay que ejecutar desde la carpeta del proyecto (la que tiene `main.py`). |
| El programa "se queda parado" | Está esperando a que cierres la ventana del gráfico. |
| "Todavía no hay columnas numéricas" | Falta limpiar los datos (opción 3). |
| `python` no se reconoce | Probar `py main.py`. |
| "La ejecución de scripts está deshabilitada" | Ejecutar una vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` y responder `S`. |
| Aparece `>>>` en la terminal | Estáis dentro de Python. Escribid `exit()`. |
