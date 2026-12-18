# ============================================================
# ANÁLISIS EXPLORATORIO DEL IPC
# ============================================================

import pandas as pd


# ------------------------------------------------------------
# 1. EVOLUCIÓN HISTÓRICA DEL IPC
# ------------------------------------------------------------

def prepare_ipc_historical(df_ipc_nacional):

    """
    Prepara la evolución histórica del índice general
    del IPC nacional mediante medias anuales.

    Periodo de estudio: 2002-2025.
    """

    # Filtramos el índice general y los años de estudio
    df_evolucion = df_ipc_nacional.loc[
        (df_ipc_nacional['grupos_gasto'] == 'indice_general') &
        (df_ipc_nacional['tipo_dato'] == 'indice') &
        (df_ipc_nacional['ano'].between(2002, 2025))
    ].copy()

    # Calculamos la media anual del índice
    ipc_anual = (
        df_evolucion
        .groupby('ano', as_index=False)
        .agg(
            ipc_medio_anual=('total', 'mean')
        )
        .sort_values('ano')
        .reset_index(drop=True)
    )

    return ipc_anual


# ------------------------------------------------------------
# 2. EVOLUCIÓN MENSUAL DEL IPC EN 2026
# ------------------------------------------------------------

def prepare_ipc_2026(df_ipc_nacional):

    """
    Prepara la evolución mensual del índice general
    del IPC nacional durante 2026.
    """

    # Filtramos el índice general de 2026
    df_evolucion_2026 = df_ipc_nacional.loc[
        (df_ipc_nacional['grupos_gasto'] == 'indice_general') &
        (df_ipc_nacional['tipo_dato'] == 'indice') &
        (df_ipc_nacional['ano'] == 2026)
    ].copy()

    # Ordenamos los datos por mes
    df_evolucion_2026 = (
        df_evolucion_2026
        .sort_values('mes')
        .reset_index(drop=True)
    )

    return df_evolucion_2026


# ------------------------------------------------------------
# 3. INCREMENTO ACUMULADO DEL IPC POR CCAA
# ------------------------------------------------------------

def prepare_ipc_ccaa_incremento(df_ipc_ccaa, nombres_ccaa_limpio):

    """
    Calcula el incremento acumulado del IPC por comunidad
    autónoma respecto al año 2002.
    """

    # Filtramos el índice general y los años de estudio
    df_incremento = df_ipc_ccaa.loc[
        (df_ipc_ccaa['grupos_gasto'] == 'indice_general') &
        (df_ipc_ccaa['tipo_dato'] == 'indice') &
        (df_ipc_ccaa['ano'].between(2002, 2025))
    ].copy()

    # Calculamos el IPC medio anual por CCAA
    ipc_ccaa_anual = (
        df_incremento
        .groupby(['ano', 'ccaa'], as_index=False)
        .agg(
            ipc_medio_ccaa=('total', 'mean')
        )
        .sort_values(['ccaa', 'ano'])
    )

    # Creamos nombres legibles
    ipc_ccaa_anual['ccaa_nombre'] = (
        ipc_ccaa_anual['ccaa']
        .map(nombres_ccaa_limpio)
        .fillna(ipc_ccaa_anual['ccaa'])
    )

    # Transformamos los datos a formato matriz
    ipc_heatmap = ipc_ccaa_anual.pivot(
        index='ccaa_nombre',
        columns='ano',
        values='ipc_medio_ccaa'
    )

    # Nos aseguramos de que los valores sean numéricos
    ipc_heatmap = ipc_heatmap.apply(
        pd.to_numeric,
        errors='coerce'
    ).astype(float)

    # Calculamos el incremento porcentual respecto a 2002
    ipc_incremento_pct = (
        ipc_heatmap
        .div(ipc_heatmap[2002], axis=0)
        .sub(1)
        .mul(100)
    )

    # Ordenamos las CCAA según el incremento acumulado en 2025
    ipc_incremento_pct = ipc_incremento_pct.sort_values(
        by=2025,
        ascending=False
    )

    return ipc_incremento_pct


# ------------------------------------------------------------
# 4. EVOLUCIÓN DEL IPC POR GRUPOS DE CONSUMO
# ------------------------------------------------------------

def prepare_ipc_group_evolution(df_ipc_nacional, nombres_grupos_limpio):

    """
    Calcula la evolución del IPC por grupos de consumo
    mediante índices con base 2002 = 100.
    """

    # Seleccionamos los grupos de consumo
    df_grupos = df_ipc_nacional.loc[
        (df_ipc_nacional['grupos_gasto'] != 'indice_general') &
        (df_ipc_nacional['tipo_dato'] == 'indice') &
        (df_ipc_nacional['ano'].between(2002, 2025))
    ].copy()

    # Calculamos el IPC medio anual por grupo
    df_medio_grupos = (
        df_grupos
        .groupby(['ano', 'grupos_gasto'], as_index=False)
        .agg(
            ipc_grupo_anual=('total', 'mean')
        )
        .sort_values(['grupos_gasto', 'ano'])
    )

    # Obtenemos el índice de referencia de 2002
    ipc_base = (
        df_medio_grupos.loc[
            df_medio_grupos['ano'] == 2002,
            ['grupos_gasto', 'ipc_grupo_anual']
        ]
        .set_index('grupos_gasto')['ipc_grupo_anual']
    )

    # Asociamos el valor de referencia a todos los años
    df_medio_grupos['ipc_base_2002'] = (
        df_medio_grupos['grupos_gasto'].map(ipc_base)
    )

    # Eliminamos grupos sin referencia en 2002
    df_medio_grupos = df_medio_grupos.dropna(
        subset=['ipc_base_2002']
    ).copy()

    # Calculamos el índice con base 2002 = 100
    df_medio_grupos['indice_base_2002'] = (
        df_medio_grupos['ipc_grupo_anual'] /
        df_medio_grupos['ipc_base_2002'] * 100
    )

    # Creamos nombres legibles
    df_medio_grupos['grupos_nombre'] = (
        df_medio_grupos['grupos_gasto']
        .map(nombres_grupos_limpio)
        .fillna(df_medio_grupos['grupos_gasto'])
    )

    # Ordenamos los grupos según el valor de 2025
    valores_2025 = (
        df_medio_grupos.loc[
            df_medio_grupos['ano'] == 2025,
            ['grupos_nombre', 'indice_base_2002']
        ]
        .sort_values('indice_base_2002', ascending=False)
    )

    orden_grupos_2025 = valores_2025['grupos_nombre'].tolist()

    return df_medio_grupos, orden_grupos_2025

# ------------------------------------------------------------
# 5. EVOLUCIÓN DE LA INFLACIÓN INTERANUAL (2002-2025)
# ------------------------------------------------------------

def prepare_ipc_interannual(df_ipc_nacional):

    """
    Prepara la evolución histórica de la inflación interanual
    del IPC general nacional mediante medias anuales de las
    tasas mensuales de variación interanual.
    """

    # Filtramos el índice general y la variación interanual
    df_evolucion = df_ipc_nacional.loc[
        (df_ipc_nacional['grupos_gasto'] == 'indice_general') &
        (df_ipc_nacional['tipo_dato'] == 'variacion_anual') &
        (df_ipc_nacional['ano'].between(2002, 2025))
    ].copy()

    # Calculamos la media anual de las tasas interanuales mensuales
    ipc_anual_interanual = (
        df_evolucion
        .groupby('ano', as_index=False)
        .agg(
            tasa_media_anual=('total', 'mean')
        )
        .sort_values('ano')
        .reset_index(drop=True)
    )

    return ipc_anual_interanual

# ------------------------------------------------------------
# 6. PATRONES ESTACIONALES DE LA INFLACIÓN POR GRUPO
# ------------------------------------------------------------

def prepare_ipc_monthly_pattern(df_ipc_nacional, nombres_grupos_limpio):

    """
    Calcula la variación mensual media del IPC por mes
    y grupo de consumo durante el periodo 2002-2025.

    Devuelve una matriz preparada para el mapa de calor.
    """

    # Filtramos las variaciones mensuales de los grupos de consumo
    df_variacion = df_ipc_nacional.loc[
        (df_ipc_nacional['grupos_gasto'] != 'indice_general') &
        (df_ipc_nacional['tipo_dato'] == 'variacion_mensual') &
        (df_ipc_nacional['ano'].between(2002, 2025)) &
        (df_ipc_nacional['mes'].between(1, 12))
    ].copy()

    # Calculamos la variación mensual media por mes y grupo
    patron_mensual_grupo = (
        df_variacion
        .groupby(['mes', 'grupos_gasto'], as_index=False)
        .agg(
            variacion_mensual=('total', 'mean')
        )
        .sort_values(['grupos_gasto', 'mes'])
    )

    # Creamos nombres legibles para los grupos
    patron_mensual_grupo['grupos_nombre'] = (
        patron_mensual_grupo['grupos_gasto']
        .map(nombres_grupos_limpio)
        .fillna(patron_mensual_grupo['grupos_gasto'])
    )

    # Organizamos los datos:
    # grupos de consumo en filas y meses en columnas
    matriz_mensual = patron_mensual_grupo.pivot(
        index='grupos_nombre',
        columns='mes',
        values='variacion_mensual'
    )

    # Aseguramos que los meses aparecen en orden
    matriz_mensual = matriz_mensual.reindex(
        columns=range(1, 13)
    )

    # Nos aseguramos de que los valores sean numéricos
    matriz_mensual = matriz_mensual.astype(float)

    # Ordenamos los grupos según su mayor variación mensual media positiva
    orden_grupos = (
        matriz_mensual
        .max(axis=1)
        .sort_values(ascending=False)
        .index
    )

    matriz_mensual = matriz_mensual.reindex(
        index=orden_grupos
    )

    return matriz_mensual