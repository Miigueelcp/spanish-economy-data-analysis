import pandas as pd


def prepare_ecv_income_evolution(df_ecv_nacional):
    """
    Prepara la evolución de la renta neta media por unidad de consumo,
    con y sin alquiler imputado (2008-2025).
    """

    # Renta neta media por unidad de consumo sin alquiler imputado
    df_renta_consumo = df_ecv_nacional.loc[
        (df_ecv_nacional['tipo_renta'] == 'renta_unidad_consumo') &
        (df_ecv_nacional['ano'].between(2008, 2025))
    ].copy()

    media_nacional_consumo = (
        df_renta_consumo
        .groupby('ano', as_index=False)
        .agg(renta_consumo=('total', 'mean'))
        .sort_values('ano')
        .reset_index(drop=True)
    )

    # Renta neta media por unidad de consumo con alquiler imputado
    df_renta_consumo_alquiler = df_ecv_nacional.loc[
        (df_ecv_nacional['tipo_renta'] == 'renta_unidad_consumo_alquiler_imputado') &
        (df_ecv_nacional['ano'].between(2008, 2025))
    ].copy()

    media_nacional_consumo_alquiler = (
        df_renta_consumo_alquiler
        .groupby('ano', as_index=False)
        .agg(renta_consumo_alquiler=('total', 'mean'))
        .sort_values('ano')
        .reset_index(drop=True)
    )

    return media_nacional_consumo, media_nacional_consumo_alquiler


def prepare_ecv_person_income_evolution(df_ecv_nacional):
    """
    Prepara la evolución de la renta neta media anual por persona,
    con y sin alquiler imputado (2008-2025).
    """

    # Renta neta media por persona sin alquiler imputado
    df_renta_persona = df_ecv_nacional.loc[
        (df_ecv_nacional['tipo_renta'] == 'renta_neta_persona') &
        (df_ecv_nacional['ano'].between(2008, 2025))
    ].copy()

    media_nacional_persona = (
        df_renta_persona
        .groupby('ano', as_index=False)
        .agg(renta_persona=('total', 'mean'))
        .sort_values('ano')
        .reset_index(drop=True)
    )

    # Renta neta media por persona con alquiler imputado
    df_renta_persona_alquiler = df_ecv_nacional.loc[
        (df_ecv_nacional['tipo_renta'] == 'renta_persona_alquiler_imputado') &
        (df_ecv_nacional['ano'].between(2008, 2025))
    ].copy()

    media_nacional_persona_alquiler = (
        df_renta_persona_alquiler
        .groupby('ano', as_index=False)
        .agg(renta_persona_alquiler=('total', 'mean'))
        .sort_values('ano')
        .reset_index(drop=True)
    )

    return media_nacional_persona, media_nacional_persona_alquiler


def prepare_ecv_ccaa_income_evolution(
    df_ecv_ccaa,
    nombres_ccaa_limpio):
    """
    Prepara la evolución de la renta neta media por unidad de consumo
    en las CCAA, con y sin alquiler imputado (2008-2025).
    """

    # Función auxiliar para preparar cada indicador
    def _prepare_income_matrix(tipo_renta):

        df_renta = df_ecv_ccaa.loc[
            (df_ecv_ccaa['tipo_renta'] == tipo_renta) &
            (df_ecv_ccaa['ano'].between(2008, 2025))
        ].copy()

        # Calculamos la renta media por comunidad autónoma y año
        consumo_ccaa = (
            df_renta
            .groupby(['ano', 'ccaa'], as_index=False)
            .agg(renta_media=('total', 'mean'))
            .sort_values(['ano', 'ccaa'])
        )

        # Asignamos nombres legibles a las comunidades autónomas
        consumo_ccaa['ccaa_nombre'] = (
            consumo_ccaa['ccaa']
            .map(nombres_ccaa_limpio)
            .fillna(consumo_ccaa['ccaa'])
        )

        # Transformamos los datos en una matriz
        matriz = consumo_ccaa.pivot(
            index='ccaa_nombre',
            columns='ano',
            values='renta_media'
        )

        return matriz

    # Renta sin alquiler imputado
    matriz_consumo_ccaa = _prepare_income_matrix(
        'renta_unidad_consumo'
    )

    # Renta con alquiler imputado
    matriz_consumo_ccaa_alquiler = _prepare_income_matrix(
        'renta_unidad_consumo_alquiler_imputado'
    )

    # Mantenemos el mismo orden de CCAA y años en ambos mapas
    orden_ccaa = sorted(
        set(matriz_consumo_ccaa.index) |
        set(matriz_consumo_ccaa_alquiler.index)
    )

    anios = list(range(2008, 2026))

    matriz_consumo_ccaa = matriz_consumo_ccaa.reindex(
        index=orden_ccaa,
        columns=anios
    )

    matriz_consumo_ccaa_alquiler = matriz_consumo_ccaa_alquiler.reindex(
        index=orden_ccaa,
        columns=anios
    )

    # Aseguramos que ambas matrices sean numéricas
    matriz_consumo_ccaa = matriz_consumo_ccaa.astype(float)
    matriz_consumo_ccaa_alquiler = matriz_consumo_ccaa_alquiler.astype(float)

    return matriz_consumo_ccaa, matriz_consumo_ccaa_alquiler