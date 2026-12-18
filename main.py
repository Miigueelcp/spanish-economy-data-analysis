# ============================================================
# ANÁLISIS DE LA ECONOMÍA ESPAÑOLA MEDIANTE DATOS DEL INE
# ============================================================


# ------------------------------------------------------------
# 1. IMPORTACIÓN DE MÓDULOS
# ------------------------------------------------------------

from src.data.load_data import load_datasets

from src.analysis.data_overview import (
    show_data_preview,
    show_data_diagnostics
)

from src.data.cleaning import clean_datasets

from src.analysis.eda_ipc import (
    prepare_ipc_historical,
    prepare_ipc_2026,
    prepare_ipc_ccaa_incremento,
    prepare_ipc_group_evolution,
    prepare_ipc_interannual,
    prepare_ipc_monthly_pattern
)

from src.visualization.plots_ipc import (
    plot_ipc_historical,
    plot_ipc_2026,
    plot_ipc_ccaa_incremento,
    plot_ipc_group_evolution,
    plot_ipc_interannual,
    plot_ipc_monthly_pattern
)

from src.visualization.labels import (
    nombres_ccaa_limpio,
    nombres_grupos_limpio
)

from src.analysis.eda_epf import (
    prepare_epf_household_evolution,
    prepare_epf_person_evolution,
    prepare_epf_quintile_evolution,
    prepare_epf_quintile_budget_distribution,
    prepare_epf_quintile_horizontal_distribution
)

from src.visualization.plots_epf import (
    plot_epf_household_evolution,
    plot_epf_person_evolution,
    plot_epf_quintile_evolution,
    plot_epf_quintile_budget_distribution,
    plot_epf_quintile_horizontal_distribution
)

from src.analysis.eda_ecv import (
    prepare_ecv_income_evolution,
    prepare_ecv_person_income_evolution,
    prepare_ecv_ccaa_income_evolution
)

from src.visualization.plots_ecv import (
    plot_ecv_income_evolution,
    plot_ecv_person_income_evolution,
    plot_ecv_ccaa_income_evolution
)

from src.data.mysql import export_datasets_to_mysql

from src.data.extract_mysql import extract_joined_datasets_from_mysql

from src.analysis.eda_ipc_epf import (
    prepare_ipc_epf_correlation,
    prepare_ipc_epf_metric_distributions,
    prepare_ipc_epf_group_contribution,
    prepare_ipc_epf_contribution_ranking,
    prepare_ipc_epf_group_evolution
)

from src.visualization.plots_ipc_epf import (
    plot_ipc_epf_correlation,
    plot_ipc_epf_metric_distributions,
    plot_ipc_epf_group_contribution,
    plot_ipc_epf_contribution_ranking,
    plot_ipc_epf_group_evolution
)

from src.analysis.eda_ipc_ecv import (
    prepare_ipc_ecv_correlation,
    prepare_ipc_ecv_metric_distributions,
    prepare_ipc_ecv_inflation_income_relation,
    prepare_ipc_ecv_national_purchasing_power,
    prepare_ipc_ecv_real_income_inflation_relation
)

from src.visualization.plots_ipc_ecv import (
    plot_ipc_ecv_correlation,
    plot_ipc_ecv_metric_distributions,
    plot_ipc_ecv_inflation_income_relation,
    plot_ipc_ecv_national_purchasing_power,
    plot_ipc_ecv_national_purchasing_power_alquiler,
    plot_ipc_ecv_real_income_inflation_relation
)

from src.modeling.ml_ipc import (
    prepare_ipc_ml_data,
    train_evaluate_ipc_models,
    forecast_future_ipc,
    prepare_ipc_2026_forecast_summary,
    prepare_ipc_2027_forecast_summary
)

from src.visualization.plots_ml_ipc import (
    plot_ipc_model_predictions,
    plot_ipc_2026_forecast,
    plot_ipc_2027_forecast
)

# ------------------------------------------------------------
# 2. EJECUCIÓN PRINCIPAL DEL PROYECTO
# ------------------------------------------------------------

def main():

    # --------------------------------------------------------
    # 2.1. CARGA DE LOS DATASETS ORIGINALES
    # --------------------------------------------------------

    # Cargamos los tres conjuntos de datos originales procedentes
    # del INE: IPC, EPF y ECV.
    dataframes = load_datasets()

    # Recuperamos cada DataFrame para facilitar su utilización
    # en las siguientes fases del análisis.
    df_ipc = dataframes['IPC']
    df_epf = dataframes['EPF']
    df_ecv = dataframes['ECV']


    # --------------------------------------------------------
    # 2.2. EXPLORACIÓN INICIAL DE LOS DATOS
    # --------------------------------------------------------

    # Realizamos una primera inspección de los datasets para
    # conocer su estructura, las variables disponibles y algunos
    # de los registros que contienen.
    show_data_preview(dataframes)

    # Comprobamos las principales características de los datos,
    # prestando especial atención a los tipos de variables,
    # valores ausentes y posibles problemas de calidad.
    show_data_diagnostics(dataframes)

    # ========================================================
    # 3. LIMPIEZA Y TRANSFORMACIÓN DE LOS DATOS
    # ========================================================

    # --------------------------------------------------------
    # 3.1. LIMPIEZA GENERAL DE LOS DATASETS
    # --------------------------------------------------------

    # Aplicamos los procesos de limpieza y transformación
    # necesarios para preparar los datos para su posterior análisis.
    #
    # Esta fase incluye, entre otras operaciones, la normalización
    # de variables y categorías, la conversión de tipos de datos
    # y la separación de los conjuntos según su ámbito geográfico
    # o nivel de desagregación.

    print('\n' + '=' * 60)
    print('LIMPIEZA Y TRANSFORMACIÓN DE LOS DATASETS')
    print('=' * 60)

    dataframes_limpios = clean_datasets(dataframes)


    # --------------------------------------------------------
    # 3.2. RECUPERACIÓN DE LOS DATASETS LIMPIOS
    # --------------------------------------------------------

    # Recuperamos los DataFrames resultantes de la limpieza,
    # diferenciando entre los conjuntos originales y sus
    # correspondientes desgloses.

    # Datos generales de cada operación estadística.
    df_ipc = dataframes_limpios['ipc']
    df_epf = dataframes_limpios['epf']
    df_ecv = dataframes_limpios['ecv']

    # Índice de Precios de Consumo (IPC).
    df_ipc_nacional = dataframes_limpios['ipc_nacional']
    df_ipc_ccaa = dataframes_limpios['ipc_ccaa']

    # Encuesta de Condiciones de Vida (ECV).
    df_ecv_nacional = dataframes_limpios['ecv_nacional']
    df_ecv_ccaa = dataframes_limpios['ecv_ccaa']

    # Encuesta de Presupuestos Familiares (EPF).
    df_epf_total = dataframes_limpios['epf_total']
    df_epf_quintiles = dataframes_limpios['epf_quintiles']


    # ========================================================
    # 4. COMPROBACIÓN DE LOS DATASETS TRAS LA LIMPIEZA
    # ========================================================

    # --------------------------------------------------------
    # 4.1. ORGANIZACIÓN DE LOS DATASETS SEGÚN SU DESGLOSE
    # --------------------------------------------------------

    # Agrupamos los conjuntos de datos limpios en función de su
    # ámbito de análisis para facilitar su inspección.

    # Datos de ámbito nacional.
    dataframes_limpios_nacional = [
        ('IPC nacional', df_ipc_nacional),
        ('EPF total', df_epf_total),
        ('ECV nacional', df_ecv_nacional)
    ]

    # Datos desglosados por comunidades autónomas o quintiles.
    dataframes_limpios_desglosados = [
        ('IPC por CCAA', df_ipc_ccaa),
        ('EPF por quintiles', df_epf_quintiles),
        ('ECV por CCAA', df_ecv_ccaa)
    ]

    # Definimos los dos grupos de datasets que se van a recorrer.
    grupos_resultados = [
        ('DATOS DE ÁMBITO NACIONAL', dataframes_limpios_nacional),
        ('DATOS DESGLOSADOS', dataframes_limpios_desglosados)
    ]


    # --------------------------------------------------------
    # 4.2. INSPECCIÓN DE LOS RESULTADOS DE LA LIMPIEZA
    # --------------------------------------------------------

    # Mostramos las primeras cinco observaciones y las dimensiones
    # de cada DataFrame para comprobar que la transformación se
    # ha realizado correctamente.

    for titulo, lista_dataframes in grupos_resultados:

        print('\n' + '=' * 60)
        print(titulo)
        print('=' * 60)

        for nombre, df_limpio in lista_dataframes:

            print(f'\nPrimeras 5 observaciones: {nombre}')
            print('-' * 50)

            print(df_limpio.head(5))
            print(f'Dimensiones: {df_limpio.shape}')

    
    # ============================================================
    # 5. ANÁLISIS EXPLORATORIO DEL IPC
    # ============================================================

    # En esta primera fase analizamos la evolución de los precios
    # de consumo en España a partir de los datos del IPC.
    #
    # Comenzamos estudiando su comportamiento general a lo largo
    # del tiempo y posteriormente profundizamos en las diferencias
    # territoriales, los grupos de consumo y los patrones mensuales.


    # ------------------------------------------------------------
    # 5.1. EVOLUCIÓN HISTÓRICA DEL IPC
    # ------------------------------------------------------------

    # Analizamos la evolución histórica del índice general del IPC
    # a escala nacional para identificar su tendencia a largo plazo.
    #
    # Este análisis permite observar los principales cambios en
    # el nivel general de precios durante el periodo estudiado.

    ipc_anual = prepare_ipc_historical(df_ipc_nacional)

    plot_ipc_historical(ipc_anual)


    # ------------------------------------------------------------
    # 5.2. EVOLUCIÓN MENSUAL DEL IPC EN 2026
    # ------------------------------------------------------------

    # Una vez estudiada la evolución histórica, nos centramos
    # en el comportamiento más reciente del IPC durante 2026.
    #
    # Representamos su evolución mensual para observar cómo
    # ha variado el índice a lo largo del año.

    df_evolucion_2026 = prepare_ipc_2026(df_ipc_nacional)

    plot_ipc_2026(df_evolucion_2026)


    # ------------------------------------------------------------
    # 5.3. INCREMENTO ACUMULADO DEL IPC POR COMUNIDADES AUTÓNOMAS
    # ------------------------------------------------------------

    # Pasamos del análisis nacional a una perspectiva territorial.
    #
    # Calculamos el incremento acumulado del IPC para cada comunidad
    # autónoma, lo que permite comparar cómo ha evolucionado el
    # nivel de precios entre los distintos territorios.
    #
    # Utilizamos el diccionario de nombres para presentar las
    # comunidades autónomas con etiquetas más legibles.

    ipc_incremento_pct = prepare_ipc_ccaa_incremento(
        df_ipc_ccaa,
        nombres_ccaa_limpio
    )

    plot_ipc_ccaa_incremento(ipc_incremento_pct)


    # ------------------------------------------------------------
    # 5.4. EVOLUCIÓN DEL IPC POR GRUPOS DE CONSUMO
    # ------------------------------------------------------------

    # Profundizamos en las diferencias existentes entre los grupos
    # de consumo que componen la cesta del IPC.
    #
    # Calculamos la evolución de los índices medios por grupo y
    # establecemos un orden según los valores registrados en 2025.
    #
    # Esto permite identificar qué categorías han experimentado
    # mayores niveles de precios durante el periodo analizado.

    df_medio_grupos_nacional, orden_grupos_2025 = (
        prepare_ipc_group_evolution(
            df_ipc_nacional,
            nombres_grupos_limpio
        )
    )

    plot_ipc_group_evolution(
        df_medio_grupos_nacional,
        orden_grupos_2025
    )


    # ------------------------------------------------------------
    # 5.5. EVOLUCIÓN DE LA INFLACIÓN INTERANUAL
    # ------------------------------------------------------------

    # A diferencia del análisis anterior, centrado en la evolución
    # del índice de precios, aquí estudiamos la variación porcentual
    # del IPC respecto al mismo periodo del año anterior.
    #
    # Este indicador permite analizar la evolución de la inflación
    # y detectar periodos de aceleración o moderación de los precios.

    ipc_anual_interanual = prepare_ipc_interannual(
        df_ipc_nacional
    )

    plot_ipc_interannual(ipc_anual_interanual)


    # ------------------------------------------------------------
    # 5.6. PATRONES ESTACIONALES DE LA INFLACIÓN POR GRUPO
    # ------------------------------------------------------------

    # Finalmente, estudiamos el comportamiento mensual de los
    # distintos grupos de consumo para identificar posibles
    # patrones estacionales en sus variaciones de precios.
    #
    # La representación permite comparar qué categorías presentan
    # mayores incrementos o descensos en determinados meses del año.

    matriz_mensual = prepare_ipc_monthly_pattern(
        df_ipc_nacional,
        nombres_grupos_limpio
    )

    plot_ipc_monthly_pattern(matriz_mensual)


    
    # ============================================================
    # 6. ANÁLISIS EXPLORATORIO DE LA EPF
    # ============================================================

    # En este apartado analizamos la evolución del gasto de los
    # hogares españoles a partir de la Encuesta de Presupuestos
    # Familiares (EPF).
    #
    # Comenzamos estudiando el gasto medio por hogar y por persona.
    # Posteriormente, incorporamos una perspectiva distributiva
    # para comparar los hábitos de consumo entre los distintos
    # quintiles de gasto.


    # ------------------------------------------------------------
    # 6.1. EVOLUCIÓN DEL GASTO MEDIO POR HOGAR
    # ------------------------------------------------------------

    # Analizamos la evolución del gasto medio anual de los hogares
    # españoles durante el periodo estudiado.
    #
    # Este indicador permite observar los cambios en el volumen
    # de gasto de los hogares a lo largo del tiempo.

    gasto_epf_total = prepare_epf_household_evolution(
        df_epf_total
    )

    plot_epf_household_evolution(gasto_epf_total)


    # ------------------------------------------------------------
    # 6.2. EVOLUCIÓN DEL GASTO MEDIO POR PERSONA
    # ------------------------------------------------------------

    # Complementamos el análisis anterior calculando el gasto medio
    # anual por persona.
    #
    # Esta perspectiva permite estudiar la evolución del gasto
    # teniendo en cuenta el tamaño de los hogares y facilita
    # la comparación con el indicador de gasto por hogar.

    gasto_epf_persona = prepare_epf_person_evolution(
        df_epf_total
    )

    plot_epf_person_evolution(gasto_epf_persona)


    # ------------------------------------------------------------
    # 6.3. EVOLUCIÓN DEL GASTO POR GRUPO DE CONSUMO Y QUINTIL
    # ------------------------------------------------------------

    # Pasamos de los indicadores generales a un análisis más
    # detallado de los hábitos de consumo de los hogares.
    #
    # Estudiamos la evolución del gasto medio por grupo de consumo
    # para cada uno de los quintiles de gasto.
    #
    # De esta manera, podemos identificar diferencias en los
    # patrones de consumo según el nivel de gasto de los hogares.

    gasto_hogar_grupos, orden_grupos = prepare_epf_quintile_evolution(
        df_epf_quintiles,
        nombres_grupos_limpio
    )

    plot_epf_quintile_evolution(
        gasto_hogar_grupos,
        orden_grupos
    )


    # ------------------------------------------------------------
    # 6.4. DISTRIBUCIÓN PORCENTUAL DEL PRESUPUESTO POR GRUPO
    #      DE CONSUMO Y QUINTIL
    # ------------------------------------------------------------

    # Una vez analizada la evolución del gasto medio, estudiamos
    # cómo distribuyen los hogares su presupuesto entre las
    # distintas categorías de consumo.
    #
    # Calculamos el peso porcentual de cada grupo sobre el gasto
    # total de cada quintil, lo que permite comparar la estructura
    # presupuestaria de los hogares según su nivel de gasto.
    #
    # Cada quintil representa el 100 % de su propio presupuesto.

    matriz_pct = prepare_epf_quintile_budget_distribution(
        df_epf_quintiles,
        nombres_grupos_limpio
    )

    plot_epf_quintile_budget_distribution(matriz_pct)


    # ------------------------------------------------------------
    # 6.5. DISTRIBUCIÓN DEL GASTO POR GRUPO ENTRE QUINTILES
    # ------------------------------------------------------------

    # Desde una perspectiva complementaria, analizamos cómo se
    # distribuye el gasto de cada grupo de consumo entre los
    # distintos quintiles.
    #
    # Comparamos los resultados de 2016 y 2025 para observar
    # posibles cambios en la participación de cada quintil
    # dentro del gasto correspondiente a cada categoría.
    #
    # Esta representación permite identificar qué grupos de
    # consumo presentan una mayor concentración del gasto
    # en determinados quintiles y cómo ha evolucionado.

    matriz_2016, matriz_2025 = prepare_epf_quintile_horizontal_distribution(
        df_epf_quintiles,
        nombres_grupos_limpio
    )

    plot_epf_quintile_horizontal_distribution(
        matriz_2016,
        matriz_2025
    )


    
    # ============================================================
    # 7. ANÁLISIS EXPLORATORIO DE LA ECV
    # ============================================================

    # En este apartado estudiamos la evolución de la renta neta
    # media de los hogares españoles a partir de la Encuesta de
    # Condiciones de Vida (ECV).
    #
    # Analizamos los indicadores de renta desde distintas
    # perspectivas: por unidad de consumo, por persona y por
    # comunidades autónomas.
    #
    # Además, comparamos las medidas de renta que incluyen el
    # alquiler imputado con aquellas que no lo incorporan,
    # permitiendo evaluar su influencia en los resultados.


    # ------------------------------------------------------------
    # 7.1. EVOLUCIÓN DE LA RENTA NETA MEDIA POR UNIDAD DE CONSUMO
    #      A ESCALA NACIONAL
    # ------------------------------------------------------------

    # Analizamos la evolución anual de la renta neta media por
    # unidad de consumo en el conjunto de España.
    #
    # La unidad de consumo tiene en cuenta la composición y el
    # tamaño del hogar mediante una escala de equivalencia,
    # facilitando la comparación del nivel de renta entre hogares
    # con diferentes estructuras familiares.
    #
    # Comparamos los resultados con y sin alquiler imputado para
    # estudiar cómo influye su incorporación en la renta estimada.

    media_nacional_consumo, media_nacional_consumo_alquiler = (
        prepare_ecv_income_evolution(df_ecv_nacional)
    )

    plot_ecv_income_evolution(
        media_nacional_consumo,
        media_nacional_consumo_alquiler
    )


    # ------------------------------------------------------------
    # 7.2. EVOLUCIÓN DE LA RENTA NETA MEDIA POR PERSONA
    #      A ESCALA NACIONAL
    # ------------------------------------------------------------

    # Complementamos el análisis anterior utilizando la renta
    # neta media por persona como indicador de referencia.
    #
    # Esta medida permite estudiar la evolución de la renta
    # individual sin aplicar la escala de equivalencia utilizada
    # en el cálculo por unidad de consumo.
    #
    # Al igual que en el apartado anterior, comparamos los valores
    # con y sin alquiler imputado.

    media_nacional_persona, media_nacional_persona_alquiler = (
        prepare_ecv_person_income_evolution(df_ecv_nacional)
    )

    plot_ecv_person_income_evolution(
        media_nacional_persona,
        media_nacional_persona_alquiler
    )


    # ------------------------------------------------------------
    # 7.3. EVOLUCIÓN DE LA RENTA NETA MEDIA POR UNIDAD DE CONSUMO
    #      POR COMUNIDADES AUTÓNOMAS
    # ------------------------------------------------------------

    # Tras estudiar la evolución nacional de la renta, incorporamos
    # una perspectiva territorial para analizar las diferencias
    # existentes entre las comunidades autónomas.
    #
    # Construimos matrices que recogen la evolución de la renta
    # neta media por unidad de consumo en cada comunidad autónoma,
    # diferenciando entre los valores con y sin alquiler imputado.
    #
    # Esta comparación permite identificar las diferencias
    # territoriales en los niveles de renta y observar cómo
    # han evolucionado a lo largo del periodo estudiado.

    matriz_consumo_ccaa, matriz_consumo_ccaa_alquiler = (
        prepare_ecv_ccaa_income_evolution(
            df_ecv_ccaa,
            nombres_ccaa_limpio
        )
    )

    plot_ecv_ccaa_income_evolution(
        matriz_consumo_ccaa,
        matriz_consumo_ccaa_alquiler
    )


    
    # ============================================================
    # 8. CONEXIÓN CON MYSQL Y EXPORTACIÓN DE LOS DATASETS
    # ============================================================

    # ------------------------------------------------------------
    # 8.1. EXPORTACIÓN DE LOS DATASETS LIMPIOS A MYSQL
    # ------------------------------------------------------------

    # Una vez finalizados los análisis individuales del IPC, EPF y
    # ECV, almacenamos en MySQL los conjuntos de datos limpios que
    # utilizaremos posteriormente para realizar análisis conjuntos.
    #
    # Organizamos la información en dos bases de datos:
    #
    # - base_ipc_epf: contiene los datos nacionales del IPC y los
    #   datos de la EPF desglosados por quintiles.
    #
    # - base_ipc_ecv: contiene los datos del IPC y de la ECV
    #   desglosados por comunidades autónomas.
    #
    # De esta manera, centralizamos la información necesaria para
    # construir las tablas integradas mediante consultas SQL.

    export_datasets_to_mysql(
        df_ipc_nacional,
        df_epf_quintiles,
        df_ipc_ccaa,
        df_ecv_ccaa
    )


    # ============================================================
    # 9. EXTRACCIÓN DE LAS TABLAS INTEGRADAS DESDE MYSQL
    # ============================================================

    # ------------------------------------------------------------
    # 9.1. RECUPERACIÓN DE LOS DATASETS INTEGRADOS
    # ------------------------------------------------------------

    # Una vez almacenados los datos en MySQL, ejecutamos las
    # consultas SQL correspondientes para integrar la información
    # del IPC con las variables de gasto de la EPF y las variables
    # de renta de la ECV.
    #
    # Las consultas permiten relacionar ambas operaciones
    # estadísticas y obtener dos conjuntos de datos preparados
    # para desarrollar análisis conjuntos:
    #
    # - df_tabla_ipc_epf: integra la evolución de los precios
    #   con la estructura del gasto de los hogares.
    #
    # - df_tabla_ipc_ecv: relaciona la evolución de los precios
    #   con los indicadores de renta de los hogares.
    #
    # Recuperamos ambas tablas como DataFrames de pandas para
    # continuar con el análisis exploratorio en Python.

    df_tabla_ipc_epf, df_tabla_ipc_ecv = (
        extract_joined_datasets_from_mysql()
    )


    
    # ============================================================
    # 10. ANÁLISIS EXPLORATORIO CONJUNTO: IPC + EPF
    # ============================================================

    # En esta primera integración estudiamos la relación entre
    # la evolución de los precios y la estructura del gasto de
    # los hogares españoles.
    #
    # Combinamos la información del IPC con los datos de la EPF
    # para analizar cómo se relacionan las variaciones de precios
    # con el peso que representan los distintos grupos de consumo
    # en el presupuesto familiar.


    # ------------------------------------------------------------
    # 10.1. MATRIZ DE CORRELACIONES ENTRE LAS VARIABLES
    # ------------------------------------------------------------

    # Calculamos la matriz de correlaciones entre las variables
    # cuantitativas de la tabla integrada.
    #
    # Este análisis permite identificar posibles relaciones
    # lineales entre la inflación de los grupos de consumo,
    # su peso en el gasto familiar y su contribución a la inflación.

    matriz_corr_ipc_epf = prepare_ipc_epf_correlation(
        df_tabla_ipc_epf
    )

    # Representamos gráficamente las correlaciones para facilitar
    # la identificación de asociaciones entre las variables.
    plot_ipc_epf_correlation(matriz_corr_ipc_epf)


    # ------------------------------------------------------------
    # 10.2. DISTRIBUCIÓN DE LAS VARIABLES Y DETECCIÓN DE OUTLIERS
    # ------------------------------------------------------------

    # Analizamos la distribución de las principales variables
    # cuantitativas de la tabla integrada.
    #
    # Preparamos los datos necesarios para estudiar su dispersión,
    # concentración y posibles observaciones atípicas.

    df_metricas_ipc_epf = prepare_ipc_epf_metric_distributions(
        df_tabla_ipc_epf
    )

    # Representamos histogramas, curvas de densidad (KDE) y
    # diagramas de cajas (boxplots) para examinar las distribuciones
    # y detectar posibles valores atípicos.
    plot_ipc_epf_metric_distributions(
        df_metricas_ipc_epf
    )


    # ============================================================
    # 11. ANÁLISIS EXPLORATORIO CONJUNTO: IPC + ECV
    # ============================================================

    # En esta segunda integración relacionamos la evolución de
    # los precios con los indicadores de renta de los hogares.
    #
    # El objetivo es estudiar conjuntamente el comportamiento
    # de la inflación y la evolución de la renta neta media,
    # incorporando tanto la perspectiva individual como la
    # correspondiente a la unidad de consumo.


    # ------------------------------------------------------------
    # 11.1. MATRIZ DE CORRELACIONES ENTRE LAS VARIABLES
    # ------------------------------------------------------------

    # Calculamos la matriz de correlaciones entre las variables
    # cuantitativas de la tabla integrada.
    #
    # Este análisis permite explorar posibles asociaciones entre
    # la inflación y los indicadores de renta de los hogares.

    matriz_corr_ipc_ecv = prepare_ipc_ecv_correlation(
        df_tabla_ipc_ecv
    )

    # Representamos gráficamente las correlaciones obtenidas.
    plot_ipc_ecv_correlation(matriz_corr_ipc_ecv)


    # ------------------------------------------------------------
    # 11.2. DISTRIBUCIÓN DE LAS VARIABLES Y DETECCIÓN DE OUTLIERS
    # ------------------------------------------------------------

    # Estudiamos la distribución de las principales variables
    # cuantitativas de la integración IPC + ECV.
    #
    # Preparamos las métricas de inflación y renta para analizar
    # sus distribuciones, dispersión y posibles valores atípicos.

    df_metricas_ipc_ecv = prepare_ipc_ecv_metric_distributions(
        df_tabla_ipc_ecv
    )

    # Utilizamos histogramas, curvas de densidad (KDE) y diagramas
    # de cajas (boxplots) para visualizar el comportamiento de
    # las variables y detectar posibles observaciones atípicas.
    plot_ipc_ecv_metric_distributions(
        df_metricas_ipc_ecv
    )


    
    # ============================================================
    # 11.3. CONTRIBUCIÓN DE LOS GRUPOS DE CONSUMO A LA INFLACIÓN
    # ============================================================

    # Analizamos la contribución de los distintos grupos de consumo
    # a la inflación, teniendo en cuenta tanto la evolución de sus
    # precios como su peso dentro del presupuesto de los hogares.
    #
    # Para ello, calculamos la contribución de cada grupo y
    # construimos una matriz que permite comparar su evolución
    # a lo largo de los distintos años.
    #
    # De esta manera, podemos identificar qué categorías han
    # tenido una mayor incidencia en la inflación durante
    # el periodo estudiado.

    grupo_inflacion = prepare_ipc_epf_group_contribution(
        df_tabla_ipc_epf,
        nombres_grupos_limpio
    )

    # Representamos los resultados mediante un mapa de calor
    # (heatmap), que facilita la comparación de las contribuciones
    # entre grupos de consumo y años.
    plot_ipc_epf_group_contribution(grupo_inflacion)


    # ============================================================
    # 11.4. RANKING DE LOS GRUPOS SEGÚN SU CONTRIBUCIÓN
    #       A LA INFLACIÓN
    # ============================================================

    # Complementamos el análisis temporal anterior elaborando
    # un ranking de los grupos de consumo según su contribución
    # media a la inflación.
    #
    # Este enfoque permite resumir los resultados y comparar
    # qué categorías han presentado una mayor contribución
    # durante el periodo analizado.

    ranking_grupos = prepare_ipc_epf_contribution_ranking(
        df_tabla_ipc_epf,
        nombres_grupos_limpio
    )

    # Representamos el ranking para visualizar y comparar
    # la contribución media de los distintos grupos.
    plot_ipc_epf_contribution_ranking(ranking_grupos)


    # ============================================================
    # 11.5. EVOLUCIÓN DEL PESO DEL GASTO Y DE LA INFLACIÓN
    #       POR GRUPO DE CONSUMO
    # ============================================================

    # Finalmente, estudiamos conjuntamente la evolución del peso
    # del gasto familiar y de la inflación en una selección de
    # grupos de consumo.
    #
    # Seleccionamos seis categorías que permiten examinar
    # comportamientos diferenciados en la estructura del gasto
    # y en la evolución de sus precios.

    grupos_seleccionados = [
        'Bebidas alcohólicas y tabaco',
        'Seguros y finanzas',
        'Alimentos y bebidas no alcohólicas',
        'Vivienda y suministros',
        'Transporte',
        'Información y comunicaciones'
    ]

    # Preparamos los datos de los grupos seleccionados,
    # agregando la información necesaria para estudiar su
    # evolución a lo largo del periodo analizado.

    evolucion_grupos = prepare_ipc_epf_group_evolution(
        df_tabla_ipc_epf,
        nombres_grupos_limpio,
        grupos_seleccionados
    )

    # Representamos conjuntamente la evolución del peso del gasto
    # y de la inflación para comparar las tendencias de las
    # distintas categorías seleccionadas.
    plot_ipc_epf_group_evolution(
        evolucion_grupos,
        grupos_seleccionados
    )


    
    # ============================================================
    # 11.6. RELACIÓN ENTRE LA INFLACIÓN Y EL CRECIMIENTO DE LA RENTA
    # ============================================================

    # Una vez estudiadas las relaciones generales entre las variables
    # del IPC y la ECV, profundizamos en la relación entre la inflación
    # de los distintos grupos de consumo y el crecimiento de la renta
    # de los hogares.
    #
    # Para ello, relacionamos la inflación de cada grupo de consumo
    # con la evolución de la renta por unidad de consumo en las
    # distintas comunidades autónomas.
    #
    # Calculamos también las correlaciones correspondientes a cada
    # grupo para identificar posibles asociaciones entre ambas
    # variables.

    df_relacion, resumen_correlaciones = (
        prepare_ipc_ecv_inflation_income_relation(
            df_tabla_ipc_ecv,
            nombres_grupos_limpio,
            grupos_seleccionados
        )
    )

    # Representamos las relaciones mediante diagramas de dispersión
    # (scatter plots), incorporando las correlaciones calculadas
    # para facilitar la interpretación de los resultados.
    plot_ipc_ecv_inflation_income_relation(
        df_relacion,
        resumen_correlaciones,
        grupos_seleccionados
    )


    # ============================================================
    # 11.7. ANÁLISIS DEL PODER ADQUISITIVO:
    #       INTEGRACIÓN DEL IPC NACIONAL Y LA ECV NACIONAL
    # ============================================================

    # Pasamos del análisis territorial anterior a una perspectiva
    # nacional, con el objetivo de estudiar la evolución del poder
    # adquisitivo de los hogares españoles.
    #
    # Para ello, combinamos el índice general del IPC con los
    # indicadores de renta de la ECV y calculamos la renta real,
    # descontando el efecto de la evolución de los precios.
    #
    # Tomamos 2024 como año de referencia para expresar las rentas
    # en términos de poder adquisitivo de dicho año.
    #
    # De esta manera, podemos comparar la evolución de la renta
    # nominal con la renta ajustada por inflación.

    df_ipc_ecv_nacional = prepare_ipc_ecv_national_purchasing_power(
        df_ipc_nacional,
        df_ecv_nacional,
        ano_base=2024
    )

    # Representamos la evolución de la renta nominal y real por
    # unidad de consumo, sin incorporar el alquiler imputado.
    plot_ipc_ecv_national_purchasing_power(
        df_ipc_ecv_nacional
    )

    # Repetimos el análisis incorporando el alquiler imputado
    # para estudiar cómo afecta su consideración a la evolución
    # de la renta y del poder adquisitivo estimado.
    plot_ipc_ecv_national_purchasing_power_alquiler(
        df_ipc_ecv_nacional
    )


    # ============================================================
    # 11.8. RELACIÓN ENTRE LA INFLACIÓN Y EL CRECIMIENTO
    #       DE LA RENTA REAL
    # ============================================================

    # Finalmente, estudiamos la relación entre la inflación anual
    # y el crecimiento de la renta real por unidad de consumo.
    #
    # A diferencia del análisis del apartado 11.3, en el que
    # relacionábamos la inflación de distintos grupos de consumo
    # con el crecimiento de la renta, aquí trabajamos con indicadores
    # agregados a escala nacional.
    #
    # Calculamos la correlación de Pearson y su significación
    # estadística para evaluar la asociación lineal entre ambas
    # variables durante el periodo analizado.

    df_relacion_real, r, p = (
        prepare_ipc_ecv_real_income_inflation_relation(
            df_ipc_ecv_nacional
        )
    )

    # Representamos gráficamente la relación entre la inflación
    # y el crecimiento de la renta real, incorporando el coeficiente
    # de correlación y su correspondiente valor p.
    plot_ipc_ecv_real_income_inflation_relation(
        df_relacion_real,
        r,
        p
    )


    # ============================================================
    # 12. MACHINE LEARNING: PREDICCIÓN DEL IPC
    # ============================================================

    # ------------------------------------------------------------
    # 1. PREPARACIÓN DE LA SERIE TEMPORAL Y VARIABLES PREDICTORAS
    # ------------------------------------------------------------

    # Preparamos la serie temporal del IPC y construimos las variables
    # que utilizarán los modelos para realizar las predicciones.
    df_ml_ipc, df_modelo_ipc, variables_numericas = prepare_ipc_ml_data(
        df_ipc_nacional
    )

    # ------------------------------------------------------------
    # 2. ENTRENAMIENTO Y EVALUACIÓN DE MODELOS
    # ------------------------------------------------------------

    # Entrenamos y evaluamos distintos algoritmos de aprendizaje automático:
    # - Regresión Lineal.
    # - Random Forest.
    # - XGBoost.
    #
    # La evaluación se realiza utilizando los últimos 12 meses como conjunto
    # de test, respetando el orden cronológico de la serie temporal.
    #
    # Se selecciona como mejor modelo aquel que obtiene el menor MAE.

    (   df_resultados_ipc,
        resultados_test,
        modelos_entrenados,
        mejor_modelo_nombre) = train_evaluate_ipc_models(
        df_modelo_ipc,
        variables_numericas,
        n_test=12
    )

    # Mostramos los resultados obtenidos por cada algoritmo.
    print('\n' + '=' * 70)
    print('COMPARACIÓN DE MODELOS DE PREDICCIÓN DEL IPC')
    print('=' * 70)

    print(
        df_resultados_ipc
        .round(3)
        .to_string(index=False)
    )

    # Identificamos el modelo que ha obtenido el mejor resultado.
    print(f'\nMejor modelo seleccionado: {mejor_modelo_nombre}')

    # Mostramos las predicciones realizadas sobre el conjunto de test
    # y las comparamos con los valores reales del IPC.
    print('\nCOMPARACIÓN ENTRE VALORES REALES Y PREDICHOS:\n')

    print(
        resultados_test
        .round({
            'ipc_real': 3,
            'ipc_predicho': 3,
            'error': 3
        })
        .to_string(index=False)
    )

    # ------------------------------------------------------------
    # 3. REPRESENTACIÓN DE LAS PREDICCIONES DEL CONJUNTO DE TEST
    # ------------------------------------------------------------

    # Representamos los valores reales frente a los predichos
    # por el modelo que ha obtenido el mejor resultado.
    plot_ipc_model_predictions(
        resultados_test,
        mejor_modelo_nombre
    )

    # ============================================================
    # CAMBIO DE FASE: DE LA EVALUACIÓN A LA PREDICCIÓN FUTURA
    # ============================================================

    # Hasta este punto hemos entrenado y comparado varios algoritmos
    # para determinar cuál ofrece un mejor rendimiento.
    #
    # A partir de aquí dejamos de comparar modelos y utilizamos
    # exclusivamente el algoritmo seleccionado como mejor modelo.
    #
    # De esta forma, las predicciones futuras se realizan con el
    # modelo que ha obtenido el menor error absoluto medio (MAE).

    modelo_seleccionado = modelos_entrenados[mejor_modelo_nombre]

    print('\n' + '=' * 70)
    print('INICIO DE LA PREDICCIÓN FUTURA DEL IPC')
    print('=' * 70)
    print(f'Modelo utilizado: {mejor_modelo_nombre}')


    # ------------------------------------------------------------
    # 4. PREDICCIÓN DEL IPC: OCTUBRE 2026 - DICIEMBRE 2027
    # ------------------------------------------------------------

    # Realizamos 15 predicciones mensuales de forma recursiva.
    #
    # Se utiliza el modelo seleccionado anteriormente, que se vuelve
    # a entrenar con todos los datos históricos disponibles.
    #
    # Al tratarse de una predicción recursiva, los valores estimados
    # se incorporan progresivamente para construir las variables
    # predictoras de los meses siguientes.

    df_predicciones_futuras_ipc = forecast_future_ipc(
        df_ml_ipc,
        df_modelo_ipc,
        variables_numericas,
        periods=15,
        modelo=modelo_seleccionado
    )


    # ------------------------------------------------------------
    # 5. PREDICCIÓN Y RESUMEN DE 2026
    # ------------------------------------------------------------

    # Seleccionamos exclusivamente las predicciones correspondientes
    # a los últimos meses de 2026.
    df_pred_2026 = df_predicciones_futuras_ipc.loc[
        df_predicciones_futuras_ipc['ano'] == 2026
    ].copy()

    # Calculamos el IPC medio anual estimado para 2026 y su variación
    # respecto al año anterior.
    resumen_2026 = prepare_ipc_2026_forecast_summary(
        df_ml_ipc,
        df_pred_2026
    )

    ipc_medio_2026 = resumen_2026['ipc_medio_2026']
    variacion_ipc_2026 = resumen_2026['variacion_ipc_2026']

    print('\n' + '-' * 70)
    print('RESULTADOS DE LA PREDICCIÓN DEL IPC · 2026')
    print('-' * 70)
    print(f'IPC medio anual estimado: {ipc_medio_2026:.3f}')
    print(f'Variación media anual: {variacion_ipc_2026:+.2f}%')

    # Representamos la evolución observada y las predicciones
    # correspondientes a los últimos meses de 2026.
    plot_ipc_2026_forecast(
        resumen_2026['df_2026_inter'],
        resumen_2026['df_pred_inter'],
        ipc_medio_2026,
        variacion_ipc_2026
    )


    # ------------------------------------------------------------
    # 6. PREDICCIÓN Y RESUMEN DE 2027
    # ------------------------------------------------------------

    # Utilizamos las predicciones obtenidas anteriormente para calcular
    # la evolución estimada del IPC durante 2027.
    #
    # Se mantiene el mismo modelo seleccionado: no se entrena ni se
    # selecciona un algoritmo diferente para este periodo.

    resumen_2027 = prepare_ipc_2027_forecast_summary(
        df_ml_ipc,
        df_predicciones_futuras_ipc
    )

    df_pred_2027 = resumen_2027['df_pred_2027']
    df_2027_inter = resumen_2027['df_2027_inter']

    ipc_medio_2026 = resumen_2027['ipc_medio_2026']
    ipc_medio_2027 = resumen_2027['ipc_medio_2027']
    variacion_ipc_2027 = resumen_2027['variacion_ipc_2027']

    print('\n' + '-' * 70)
    print('PREDICCIONES DEL IPC · 2027')
    print('-' * 70)

    print(
        df_pred_2027[['fecha', 'ipc_predicho']]
        .round(3)
        .to_string(index=False)
    )

    print(f'\nIPC medio anual estimado 2026: {ipc_medio_2026:.3f}')
    print(f'IPC medio anual estimado 2027: {ipc_medio_2027:.3f}')
    print(f'Variación media anual 2027: {variacion_ipc_2027:+.2f}%')

    # Representamos la evolución estimada del IPC durante 2027.
    plot_ipc_2027_forecast(
        df_2027_inter,
        ipc_medio_2027,
        variacion_ipc_2027
    )





# Ejecutamos el proyecto
if __name__ == '__main__':
    main()