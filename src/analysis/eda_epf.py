# ============================================================
# ANÁLISIS EXPLORATORIO DE LA EPF
# ============================================================

import pandas as pd


# ------------------------------------------------------------
# 1. EVOLUCIÓN DEL GASTO MEDIO POR HOGAR (2016-2025)
# ------------------------------------------------------------

def prepare_epf_household_evolution(df_epf_total):

    """
    Prepara la evolución del gasto medio anual por hogar
    en España durante el periodo 2016-2025.
    """

    # Filtramos el gasto medio por hogar y el índice general
    df_gasto_hogar = df_epf_total.loc[
        (df_epf_total['tipo_gasto'] == 'gasto_hogar') &
        (df_epf_total['grupos_gasto'] == 'indice_general') &
        (df_epf_total['ano'].between(2016, 2025))
    ].copy()

    # Calculamos el gasto medio anual
    gasto_epf_total = (
        df_gasto_hogar
        .groupby('ano', as_index=False)
        .agg(
            gasto_hogar_anual=('total', 'mean')
        )
        .sort_values('ano')
        .reset_index(drop=True)
    )

    return gasto_epf_total


def prepare_epf_person_evolution(df_epf_total):
    """
    Prepara la evolución del gasto medio anual por persona (2016-2025).
    """

    df_gasto_persona = df_epf_total.loc[
        (df_epf_total['tipo_gasto'] == 'gasto_persona') &
        (df_epf_total['grupos_gasto'] == 'indice_general') &
        (df_epf_total['ano'].between(2016, 2025))
    ].copy()

    gasto_epf_persona = (
        df_gasto_persona
        .groupby('ano', as_index=False)
        .agg(gasto_anual_persona=('total', 'mean'))
        .sort_values('ano')
        .reset_index(drop=True)
    )

    return gasto_epf_persona


def prepare_epf_quintile_evolution(df_epf_quintiles, nombres_grupos_limpio):
    """
    Prepara la evolución del gasto medio anual por grupo y quintil (2016-2025).
    """

    df_evolucion_gasto = df_epf_quintiles.loc[
        (df_epf_quintiles['tipo_gasto'] == 'gasto_hogar') &
        (df_epf_quintiles['grupos_gasto'] != 'indice_general') &
        (df_epf_quintiles['ano'].between(2016, 2025))
    ].copy()

    # Aseguramos que el gasto sea numérico
    df_evolucion_gasto['total'] = pd.to_numeric(
        df_evolucion_gasto['total'],
        errors='coerce'
    )

    # Calculamos el gasto medio anual por quintil y grupo
    gasto_hogar_grupos = (
        df_evolucion_gasto
        .groupby(['quintil', 'ano', 'grupos_gasto'], as_index=False)
        .agg(gasto_medio=('total', 'mean'))
        .sort_values(['quintil', 'ano', 'grupos_gasto'])
        .reset_index(drop=True)
    )

    # Asignamos nombres legibles utilizando el diccionario de labels.py
    gasto_hogar_grupos['grupos_nombre'] = (
        gasto_hogar_grupos['grupos_gasto']
        .map(nombres_grupos_limpio)
        .fillna(gasto_hogar_grupos['grupos_gasto'])
    )

    # Ordenamos los grupos según su gasto medio global
    orden_grupos = (
        gasto_hogar_grupos
        .groupby('grupos_nombre')['gasto_medio']
        .mean()
        .sort_values(ascending=False)
        .index.tolist()
    )

    return gasto_hogar_grupos, orden_grupos


def prepare_epf_quintile_budget_distribution(
    df_epf_quintiles,
    nombres_grupos_limpio):
    """
    Prepara la distribución porcentual del gasto por grupo y quintil.
    Compara los años 2016 y 2025.
    """

    # Filtramos la distribución porcentual del gasto
    df_estudio_porcentual = df_epf_quintiles.loc[
        (df_epf_quintiles['tipo_gasto'] == 'distribucion_verticales') &
        (df_epf_quintiles['grupos_gasto'] != 'indice_general') &
        (df_epf_quintiles['ano'].between(2016, 2025))
    ].copy()

    # Aseguramos que los porcentajes sean numéricos
    df_estudio_porcentual['total'] = pd.to_numeric(
        df_estudio_porcentual['total'],
        errors='coerce'
    )

    # Calculamos el porcentaje medio por quintil, año y grupo
    distribucion_gasto = (
        df_estudio_porcentual
        .groupby(
            ['quintil', 'ano', 'grupos_gasto'],
            as_index=False
        )
        .agg(porcentaje=('total', 'mean'))
        .sort_values(['quintil', 'ano', 'grupos_gasto'])
        .reset_index(drop=True)
    )

    # Asignamos nombres legibles a los grupos de consumo
    distribucion_gasto['grupos_nombre'] = (
        distribucion_gasto['grupos_gasto']
        .map(nombres_grupos_limpio)
        .fillna(distribucion_gasto['grupos_gasto'])
    )

    # Transformamos los datos en una matriz
    matriz_gasto = distribucion_gasto.pivot(
        index=['quintil', 'ano'],
        columns='grupos_nombre',
        values='porcentaje'
    ).fillna(0)

    # Ordenamos los quintiles y seleccionamos los años de comparación
    quintiles = sorted(distribucion_gasto['quintil'].unique())
    anios_comparacion = [2016, 2025]

    orden_filas = [
        (quintil, ano)
        for quintil in quintiles
        for ano in anios_comparacion
        if (quintil, ano) in matriz_gasto.index
    ]

    matriz_gasto = matriz_gasto.reindex(index=orden_filas)

    # Ordenamos los grupos según su porcentaje medio
    orden_grupos = (
        distribucion_gasto
        .groupby('grupos_nombre')['porcentaje']
        .mean()
        .sort_values(ascending=False)
        .index
    )

    matriz_gasto = matriz_gasto.reindex(columns=orden_grupos)

    # Aseguramos que los valores de la matriz sean numéricos
    matriz_gasto = matriz_gasto.astype(float)

    # Normalizamos cada fila al 100 %
    totales = matriz_gasto.sum(axis=1).replace(0, float('nan'))

    matriz_pct = matriz_gasto.div(totales, axis=0) * 100

    return matriz_pct


def prepare_epf_quintile_horizontal_distribution(
    df_epf_quintiles,
    nombres_grupos_limpio
):
    """
    Prepara la distribución horizontal del gasto por grupo y quintil.
    Compara los años 2016 y 2025.
    """

    # Filtramos la distribución porcentual horizontal
    df_estudio_horizontal = df_epf_quintiles.loc[
        (df_epf_quintiles['tipo_gasto'] == 'distribucion_horizontales') &
        (df_epf_quintiles['grupos_gasto'] != 'indice_general') &
        (df_epf_quintiles['ano'].between(2016, 2025))
    ].copy()

    # Aseguramos que los porcentajes sean numéricos
    df_estudio_horizontal['total'] = pd.to_numeric(
        df_estudio_horizontal['total'],
        errors='coerce'
    )

    # Calculamos el porcentaje medio por quintil, año y grupo
    distribucion_gasto_horizontal = (
        df_estudio_horizontal
        .groupby(
            ['quintil', 'ano', 'grupos_gasto'],
            as_index=False
        )
        .agg(porcentaje=('total', 'mean'))
        .sort_values(['quintil', 'ano', 'grupos_gasto'])
        .reset_index(drop=True)
    )

    # Asignamos nombres legibles a los grupos de consumo
    distribucion_gasto_horizontal['grupos_nombre'] = (
        distribucion_gasto_horizontal['grupos_gasto']
        .map(nombres_grupos_limpio)
        .fillna(distribucion_gasto_horizontal['grupos_gasto'])
    )

    # Ordenamos los quintiles
    quintiles = sorted(
        distribucion_gasto_horizontal['quintil'].unique()
    )

    # Preparamos la matriz de 2016
    matriz_2016 = (
        distribucion_gasto_horizontal.loc[
            distribucion_gasto_horizontal['ano'] == 2016
        ]
        .pivot(
            index='grupos_nombre',
            columns='quintil',
            values='porcentaje'
        )
        .reindex(columns=quintiles)
    )

    # Preparamos la matriz de 2025
    matriz_2025 = (
        distribucion_gasto_horizontal.loc[
            distribucion_gasto_horizontal['ano'] == 2025
        ]
        .pivot(
            index='grupos_nombre',
            columns='quintil',
            values='porcentaje'
        )
        .reindex(columns=quintiles)
    )

    # Ordenamos los grupos según el porcentaje del quintil más alto en 2025
    orden_grupos = (
        matriz_2025[quintiles[-1]]
        .sort_values(ascending=False)
        .index
    )

    matriz_2016 = matriz_2016.reindex(index=orden_grupos)
    matriz_2025 = matriz_2025.reindex(index=orden_grupos)

    # Aseguramos que ambas matrices sean numéricas
    matriz_2016 = matriz_2016.astype(float)
    matriz_2025 = matriz_2025.astype(float)

    return matriz_2016, matriz_2025