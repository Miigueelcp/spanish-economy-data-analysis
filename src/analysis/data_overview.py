# ============================================================
# ANÁLISIS EXPLORATORIO GENERAL DE LOS DATOS
# ============================================================


# ------------------------------------------------------------
# 1. VISUALIZACIÓN INICIAL
# ------------------------------------------------------------

def show_data_preview(dataframes, n=5):

    """
    Muestra las primeras filas de cada conjunto de datos.

    Args:
        dataframes (dict): Diccionario de DataFrames.
        n (int): Número de filas que se mostrarán.
    """

    for nombre, df in dataframes.items():

        print(f'\nVisualización de las primeras {n} filas: {nombre}')
        print('-' * 50)

        print(df.head(n))

        print(f'\nDimensiones: {df.shape}')


# ------------------------------------------------------------
# 2. ANÁLISIS GENERAL DE LOS DATAFRAMES
# ------------------------------------------------------------

def show_data_diagnostics(dataframes):

    """
    Analiza la estructura, los valores nulos,
    los duplicados y las estadísticas descriptivas.
    """

    for nombre, df in dataframes.items():

        # Estructura del conjunto de datos
        print(f'\nEstructura de los datos: {nombre}')
        print('-' * 50)

        df.info()

        # Valores faltantes
        print(f'\nValores faltantes: {nombre}')
        print('-' * 50)

        print(df.isnull().sum())

        # Valores duplicados
        print(f'\nRegistros duplicados: {nombre}')
        print('-' * 50)

        print(df.duplicated().sum())

        # Estadísticas descriptivas
        print(f'\nEstadísticas descriptivas: {nombre}')
        print('-' * 50)

        print(df.describe())