# 📊 Análisis Económico y Ciencia de Datos en España

Análisis económico y ciencia de datos con fuentes del INE (IPC, EPF y ECV). Incluye integración y tratamiento de datos, análisis exploratorio, visualización y modelos de aprendizaje automático para estudiar los precios, el gasto y la renta de los hogares españoles.

## 📌 Descripción del proyecto

Este proyecto tiene como objetivo analizar la evolución de la economía española a través de diferentes indicadores económicos y sociales publicados por el **Instituto Nacional de Estadística (INE)**.

Para ello, se desarrolla un flujo de trabajo que integra distintas fuentes de información, aplica procesos de limpieza y transformación de datos, realiza análisis estadísticos y genera visualizaciones que permiten estudiar las relaciones entre los precios, los patrones de consumo y la renta de los hogares.

Además, se incorporan técnicas de aprendizaje automático para analizar y predecir la evolución del Índice de Precios de Consumo (IPC), explorando la capacidad predictiva de distintos modelos.

El proyecto combina herramientas de análisis estadístico, programación, bases de datos e inteligencia artificial, siguiendo una estructura modular que facilita la reutilización y ampliación del código.

## 🎯 Objetivos

- Analizar la evolución de los precios en España y estudiar su comportamiento a lo largo del tiempo.
- Examinar los patrones de gasto y consumo de los hogares, así como sus diferencias según las características socioeconómicas.
- Estudiar la evolución de la renta de los hogares y su relación con la inflación.
- Integrar información procedente de distintas operaciones estadísticas del INE.
- Construir procesos reproducibles de extracción, limpieza, transformación y almacenamiento de datos.
- Aplicar técnicas de aprendizaje automático para modelizar y predecir la evolución del IPC.
- Interpretar los resultados mediante visualizaciones y herramientas de análisis estadístico.

## 🏛️ Fuentes de datos

El análisis se basa en tres operaciones estadísticas del Instituto Nacional de Estadística:

| Fuente | Descripción | Información analizada |
|---|---|---|
| **IPC** | Índice de Precios de Consumo | Evolución de los precios, inflación y diferencias territoriales y por grupos de consumo. |
| **EPF** | Encuesta de Presupuestos Familiares | Estructura del gasto de los hogares, distribución por grupos de consumo y diferencias entre quintiles. |
| **ECV** | Encuesta de Condiciones de Vida | Renta de los hogares, renta por persona y unidad de consumo, y diferencias territoriales. |

**Fuente:** [Instituto Nacional de Estadística (INE)](https://www.ine.es/).

Los datos se procesan y transforman para facilitar su análisis individual y conjunto, permitiendo estudiar las relaciones entre las distintas dimensiones económicas.

## ⚙️ Metodología

El proyecto se organiza en diferentes etapas:

### 1. Extracción e integración de datos

- Carga de los conjuntos de datos originales del INE.
- Integración de información procedente del IPC, la EPF y la ECV.
- Almacenamiento y consulta de datos mediante MySQL.
- Construcción de conjuntos de datos preparados para el análisis.

### 2. Limpieza y transformación

- Tratamiento de valores ausentes y registros no válidos.
- Selección y transformación de variables.
- Homogeneización de formatos y categorías.
- Agregación de información por periodos temporales y ámbitos territoriales.
- Preparación de variables para los análisis estadísticos y modelos predictivos.

### 3. Análisis exploratorio de datos (EDA)

Se realizan análisis individuales y conjuntos para estudiar:

- La evolución histórica y mensual del IPC.
- Las diferencias en la inflación entre comunidades autónomas y grupos de consumo.
- La distribución del gasto de los hogares y su evolución.
- Las diferencias de consumo entre quintiles de gasto.
- La evolución de la renta de los hogares.
- La relación entre inflación, gasto y renta.

### 4. Visualización de datos

Se generan gráficos orientados a facilitar la interpretación de los resultados:

- Series temporales y comparaciones interanuales.
- Mapas de calor y matrices de correlación.
- Distribuciones, histogramas y diagramas de caja.
- Comparaciones territoriales.
- Análisis de contribuciones y estructuras de gasto.
- Representaciones de los resultados de los modelos predictivos.

### 5. Modelización y aprendizaje automático

Se desarrolla un proceso de modelización para estudiar y predecir la evolución del IPC.

Incluye:

- Preparación de variables predictoras.
- Entrenamiento y evaluación de diferentes modelos.
- Comparación del rendimiento predictivo.
- Selección del modelo con mejores resultados.
- Predicción de la evolución mensual del IPC para 2026 y 2027.
- Interpretación de las predicciones y análisis de resultados.

## 🧰 Tecnologías y herramientas

| Tecnología | Aplicación |
|---|---|
| **Python** | Lenguaje principal del proyecto. |
| **Pandas y NumPy** | Manipulación, limpieza y transformación de datos. |
| **SciPy** | Funciones estadísticas y herramientas de análisis científico. |
| **Matplotlib y Seaborn** | Visualización y representación gráfica. |
| **Scikit-learn** | Preparación de datos, evaluación y modelización. |
| **XGBoost** | Desarrollo de modelos de aprendizaje automático. |
| **MySQL** | Almacenamiento y consulta de datos. |
| **SQLAlchemy** | Conexión e integración entre Python y MySQL. |
| **python-dotenv** | Gestión de variables de entorno y credenciales de conexión. |
| **GitHub** | Alojamiento del repositorio y documentación del proyecto. |

## 📁 Estructura del proyecto

```text
spanish-economy-data-analysis/
│
├── data/                              # Datos originales del INE
│
├── outputs/
│   ├── figures/                       # Gráficos generados
│   └── predictions/                   # Resultados de predicciones
│
├── sql/
│   ├── base_ipc_epf.sql                # Integración de IPC y EPF
│   └── base_ipc_ecv.sql                # Integración de IPC y ECV
│
├── src/
│   ├── data/
│   │   ├── load_data.py                # Carga de datos
│   │   ├── cleaning.py                 # Limpieza y transformación
│   │   ├── mysql.py                    # Operaciones con MySQL
│   │   ├── mysql_connection.py         # Configuración de conexión a MySQL
│   │   └── extract_mysql.py             # Extracción de datos desde MySQL
│   │
│   ├── analysis/
│   │   ├── data_overview.py             # Exploración general de los datos
│   │   ├── eda_ipc.py                   # Análisis exploratorio del IPC
│   │   ├── eda_epf.py                   # Análisis exploratorio de la EPF
│   │   ├── eda_ecv.py                   # Análisis exploratorio de la ECV
│   │   ├── eda_ipc_epf.py               # Análisis conjunto de IPC y EPF
│   │   └── eda_ipc_ecv.py               # Análisis conjunto de IPC y ECV
│   │
│   ├── modeling/
│   │   └── ml_ipc.py                    # Modelización y predicción del IPC
│   │
│   ├── visualization/
│   │   ├── labels.py                    # Etiquetas y formatos gráficos
│   │   ├── plots_ipc.py                 # Visualizaciones del IPC
│   │   ├── plots_epf.py                 # Visualizaciones de la EPF
│   │   ├── plots_ecv.py                 # Visualizaciones de la ECV
│   │   ├── plots_ipc_epf.py             # Visualizaciones conjuntas de IPC y EPF
│   │   ├── plots_ipc_ecv.py             # Visualizaciones conjuntas de IPC y ECV
│   │   └── plots_ml_ipc.py              # Visualizaciones de los modelos
│   │
│   └── config.py                       # Configuración general del proyecto
│
├── main.py                             # Punto de entrada del proyecto
├── .env.example                        # Plantilla de variables de entorno
├── .gitignore                          # Archivos excluidos del repositorio
├── requirements.txt                    # Dependencias del proyecto
└── README.md                           # Documentación del proyecto
```

## 🚀 Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/USUARIO/spanish-economy-data-analysis.git

cd spanish-economy-data-analysis
```

### 2. Crear un entorno virtual

```bash
python -m venv .venv
```

Activar el entorno virtual:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar las variables de entorno

Crear un archivo `.env` a partir de `.env.example` y completar las credenciales necesarias para establecer la conexión con MySQL.

No se deben publicar credenciales ni información sensible en el repositorio.

### 5. Preparar los datos

Descargar los conjuntos de datos necesarios desde el INE y colocarlos en el directorio `data/`, siguiendo los nombres y formatos esperados por los procesos de carga.

También será necesario disponer de una instancia de MySQL correctamente configurada para ejecutar los procesos de integración y consulta.

### 6. Ejecutar el proyecto

```bash
python main.py
```

Los gráficos y resultados generados se almacenan en los directorios correspondientes dentro de `outputs/`.

## 📈 Resultados y análisis

El proyecto permite abordar distintas cuestiones relacionadas con la economía española:

- ¿Cómo han evolucionado los precios y la inflación en España?
- ¿Qué grupos de consumo han contribuido en mayor medida al incremento de los precios?
- ¿Cómo se distribuye el gasto de los hogares y qué diferencias existen entre los distintos niveles de gasto?
- ¿Cómo ha evolucionado la renta de los hogares en términos nominales y reales?
- ¿Qué relación existe entre la evolución de los precios y el crecimiento de la renta?
- ¿Hasta qué punto es posible predecir la evolución futura del IPC mediante modelos de aprendizaje automático?

Los resultados se acompañan de representaciones gráficas y análisis estadísticos que permiten contextualizar e interpretar los principales patrones observados.

## 🔮 Líneas de desarrollo

El proyecto está planteado como un análisis en evolución, con posibilidades de ampliación en diferentes direcciones:

- Incorporación de nuevas operaciones estadísticas y fuentes de información.
- Ampliación de los análisis territoriales y temporales.
- Desarrollo de nuevos modelos predictivos.
- Mejora de los procesos de extracción, transformación y almacenamiento de datos.
- Automatización de los procesos de actualización y generación de resultados.

## 👨‍💻 Autor

 **Miguel Ángel Cumplido Pavón** 
 
 [LinkedIn](https://www.linkedin.com/in/miguelángelcumplidopavón)
