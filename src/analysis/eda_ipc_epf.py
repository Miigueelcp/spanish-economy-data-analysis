import pandas as pd


def prepare_ipc_epf_correlation(df_tabla_ipc_epf):
    """
    Calcula la matriz de correlaciones de Pearson entre el año,
    la inflación, el peso del gasto y la contribución a la inflación.
    """

    # Seleccionamos las variables numéricas
    variables_numericas = [
        'ano',
        'inflacion_grupo',
        'peso_gasto',
        'contribucion_inflacion'
    ]

    # Seleccionamos las variables y aseguramos su formato numérico
    df_corr_ipc_epf = (
        df_tabla_ipc_epf[variables_numericas]
        .copy()
        .apply(pd.to_numeric, errors='coerce')
    )

    # Calculamos la matriz de correlaciones de Pearson
    matriz_corr_ipc_epf = df_corr_ipc_epf.corr(method='pearson')

    return matriz_corr_ipc_epf

def prepare_ipc_epf_metric_distributions(df_tabla_ipc_epf):
    """
    Prepara las variables métricas de IPC y EPF para estudiar
    sus distribuciones y posibles valores atípicos.
    """

    # Seleccionamos las variables métricas, excluyendo el año
    variables_metricas = [
        'inflacion_grupo',
        'peso_gasto',
        'contribucion_inflacion'
    ]

    df_metricas = df_tabla_ipc_epf[variables_metricas].copy()

    # Aseguramos que todas las variables sean numéricas
    df_metricas = df_metricas.apply(
        pd.to_numeric,
        errors='coerce'
    )

    return df_metricas

def prepare_ipc_epf_group_contribution(
    df_tabla_ipc_epf,
    nombres_grupos_limpio):
    """
    Prepara la contribución media de los grupos de consumo a la inflación
    por año, promediando las contribuciones de los distintos quintiles.
    """

    # Trabajamos sobre una copia
    df_contribucion = df_tabla_ipc_epf.copy()

    # Aseguramos que las variables sean numéricas
    df_contribucion['contribucion_inflacion'] = pd.to_numeric(
        df_contribucion['contribucion_inflacion'],
        errors='coerce'
    )

    df_contribucion['ano'] = pd.to_numeric(
        df_contribucion['ano'],
        errors='coerce'
    )

    # Asignamos nombres legibles a los grupos de consumo
    df_contribucion['grupos_nombre'] = (
        df_contribucion['grupos_gasto']
        .map(nombres_grupos_limpio)
        .fillna(df_contribucion['grupos_gasto'])
    )

    # Transformamos los datos en una matriz
    grupo_inflacion = df_contribucion.pivot_table(
        index='grupos_nombre',
        columns='ano',
        values='contribucion_inflacion',
        aggfunc='mean'
    )

    # Ordenamos los grupos de mayor a menor contribución media
    orden_grupos = (
        df_contribucion
        .groupby('grupos_nombre')['contribucion_inflacion']
        .mean()
        .sort_values(ascending=False)
        .index
    )

    grupo_inflacion = grupo_inflacion.reindex(orden_grupos)

    # Redondeamos los valores y evitamos mostrar -0.00
    grupo_inflacion = grupo_inflacion.round(2)
    grupo_inflacion = grupo_inflacion.mask(grupo_inflacion == 0, 0)

    return grupo_inflacion

def prepare_ipc_epf_contribution_ranking(
    df_tabla_ipc_epf,
    nombres_grupos_limpio):
    """
    Calcula la contribución media a la inflación por grupo de consumo
    durante el periodo 2016-2025.
    """

    # Seleccionamos las variables necesarias
    df_ranking = df_tabla_ipc_epf[
        ['grupos_gasto', 'contribucion_inflacion']
    ].copy()

    # Aseguramos que la contribución sea numérica
    df_ranking['contribucion_inflacion'] = pd.to_numeric(
        df_ranking['contribucion_inflacion'],
        errors='coerce'
    )

    # Asignamos nombres legibles a los grupos de consumo
    df_ranking['grupos_nombre'] = (
        df_ranking['grupos_gasto']
        .map(nombres_grupos_limpio)
        .fillna(df_ranking['grupos_gasto'])
    )

    # Calculamos la contribución media de cada grupo
    ranking_grupos = (
        df_ranking
        .dropna(subset=['contribucion_inflacion'])
        .groupby('grupos_nombre', as_index=False)
        .agg(
            contribucion_media=('contribucion_inflacion', 'mean')
        )
        .sort_values(
            'contribucion_media',
            ascending=False
        )
        .reset_index(drop=True)
    )

    return ranking_grupos

def prepare_ipc_epf_group_evolution(
    df_tabla_ipc_epf,
    nombres_grupos_limpio,
    grupos_seleccionados):
    """
    Prepara la evolución anual del peso del gasto y la inflación
    para los grupos de consumo seleccionados (2016-2025).
    """

    # Trabajamos sobre una copia para no modificar el DataFrame original
    df_evolucion = df_tabla_ipc_epf.copy()

    # Asignamos nombres legibles a los grupos de consumo
    df_evolucion['grupos_nombre'] = (
        df_evolucion['grupos_gasto']
        .map(nombres_grupos_limpio)
        .fillna(df_evolucion['grupos_gasto'])
    )

    # Seleccionamos los grupos de interés
    df_evolucion = df_evolucion.loc[
        df_evolucion['grupos_nombre'].isin(grupos_seleccionados)
    ].copy()

    # Aseguramos que las variables sean numéricas
    columnas_numericas = [
        'ano',
        'peso_gasto',
        'inflacion_grupo'
    ]

    df_evolucion[columnas_numericas] = (
        df_evolucion[columnas_numericas]
        .apply(pd.to_numeric, errors='coerce')
    )

    # Calculamos las medias anuales del peso del gasto y la inflación
    evolucion_grupos = (
        df_evolucion
        .groupby(['ano', 'grupos_nombre'], as_index=False)
        .agg(
            peso_gasto=('peso_gasto', 'mean'),
            inflacion_grupo=('inflacion_grupo', 'mean')
        )
        .sort_values(['grupos_nombre', 'ano'])
        .reset_index(drop=True)
    )

    # Comprobamos si todos los grupos seleccionados están disponibles
    grupos_no_encontrados = (
        set(grupos_seleccionados) -
        set(evolucion_grupos['grupos_nombre'].unique())
    )

    if grupos_no_encontrados:
        print(
            'Grupos seleccionados sin datos:',
            sorted(grupos_no_encontrados)
        )

    return evolucion_grupos