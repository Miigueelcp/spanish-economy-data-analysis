import pandas as pd

from scipy import stats


def prepare_ipc_ecv_correlation(df_tabla_ipc_ecv):
    """
    Calcula la matriz de correlaciones de Pearson entre el año,
    la inflación anual y los indicadores de renta de la ECV.
    """

    # Seleccionamos las variables numéricas
    variables_numericas = [
        'ano',
        'inflacion_anual',
        'renta_persona',
        'renta_unidad_consumo',
        'renta_persona_alquiler',
        'renta_unidad_consumo_alquiler'
    ]

    # Seleccionamos las variables y aseguramos su formato numérico
    df_corr_ipc_ecv = (
        df_tabla_ipc_ecv[variables_numericas]
        .copy()
        .apply(pd.to_numeric, errors='coerce')
    )

    # Calculamos la matriz de correlaciones de Pearson
    matriz_corr_ipc_ecv = df_corr_ipc_ecv.corr(method='pearson')

    return matriz_corr_ipc_ecv

def prepare_ipc_ecv_metric_distributions(df_tabla_ipc_ecv):
    """
    Prepara las variables métricas de IPC y ECV para estudiar
    sus distribuciones y posibles valores atípicos.
    """

    # Inflación: mantenemos las observaciones por CCAA,
    # año y grupo de consumo
    inflacion = pd.to_numeric(
        df_tabla_ipc_ecv['inflacion_anual'],
        errors='coerce'
    ).dropna().reset_index(drop=True)

    # Renta: eliminamos las repeticiones generadas por la unión
    # con los diferentes grupos de consumo
    df_rentas = (
        df_tabla_ipc_ecv
        .drop_duplicates(subset=['ccaa', 'ano'])
        .copy()
    )

    # Seleccionamos los indicadores de renta
    variables_renta = [
        'renta_persona',
        'renta_unidad_consumo',
        'renta_persona_alquiler',
        'renta_unidad_consumo_alquiler'
    ]

    df_rentas = (
        df_rentas[variables_renta]
        .apply(pd.to_numeric, errors='coerce')
        .reset_index(drop=True)
    )

    # Construimos el DataFrame con las variables métricas
    df_metricas = pd.DataFrame({
        'inflacion_anual': inflacion
    })

    df_metricas = pd.concat(
        [df_metricas, df_rentas],
        axis=1
    )

    return df_metricas

def prepare_ipc_ecv_inflation_income_relation(
    df_tabla_ipc_ecv,
    nombres_grupos_limpio,
    grupos_seleccionados):
    """
    Prepara la relación entre la inflación de los grupos de consumo
    y el crecimiento anual de la renta por unidad de consumo.
    """

    # Obtenemos una observación de renta por CCAA y año
    df_renta = (
        df_tabla_ipc_ecv[
            ['ccaa', 'ano', 'renta_unidad_consumo']
        ]
        .drop_duplicates(subset=['ccaa', 'ano'])
        .sort_values(['ccaa', 'ano'])
        .copy()
    )

    # Aseguramos que la renta sea numérica
    df_renta['renta_unidad_consumo'] = pd.to_numeric(
        df_renta['renta_unidad_consumo'],
        errors='coerce'
    )

    # Calculamos el crecimiento anual de la renta
    df_renta['crecimiento_renta'] = (
        df_renta
        .groupby('ccaa')['renta_unidad_consumo']
        .pct_change(fill_method=None) * 100
    )

    # Relacionamos el crecimiento de la renta con la inflación
    df_relacion = df_tabla_ipc_ecv.merge(
        df_renta[['ccaa', 'ano', 'crecimiento_renta']],
        on=['ccaa', 'ano'],
        how='left',
        validate='many_to_one'
    )

    # Asignamos nombres legibles a los grupos de consumo
    df_relacion['grupos_nombre'] = (
        df_relacion['grupos_gasto']
        .map(nombres_grupos_limpio)
        .fillna(df_relacion['grupos_gasto'])
    )

    # Seleccionamos los grupos de consumo de interés
    df_relacion = df_relacion.loc[
        df_relacion['grupos_nombre'].isin(grupos_seleccionados)
    ].copy()

    # Aseguramos que las variables sean numéricas
    columnas_numericas = [
        'inflacion_anual',
        'crecimiento_renta'
    ]

    df_relacion[columnas_numericas] = (
        df_relacion[columnas_numericas]
        .apply(pd.to_numeric, errors='coerce')
    )

    # Calculamos las correlaciones de Pearson por grupo
    resultados_correlacion = []

    for grupo in grupos_seleccionados:

        datos = df_relacion.loc[
            df_relacion['grupos_nombre'] == grupo,
            ['inflacion_anual', 'crecimiento_renta']
        ].dropna()

        # Comprobamos que haya observaciones suficientes
        # y variabilidad en ambas variables
        if (
            len(datos) >= 3
            and datos['inflacion_anual'].nunique() > 1
            and datos['crecimiento_renta'].nunique() > 1
        ):
            r, p = stats.pearsonr(
                datos['inflacion_anual'],
                datos['crecimiento_renta']
            )
        else:
            r, p = float('nan'), float('nan')

        resultados_correlacion.append({
            'grupos_nombre': grupo,
            'correlacion': r,
            'p_valor': p,
            'n': len(datos)
        })

    resumen_correlaciones = pd.DataFrame(
        resultados_correlacion
    )

    return df_relacion, resumen_correlaciones

def prepare_ipc_ecv_national_purchasing_power(
    df_ipc_nacional,
    df_ecv_nacional,
    ano_base=2024):
    """
    Integra el IPC nacional y la ECV nacional para calcular
    la renta real por unidad de consumo en euros constantes
    del año base seleccionado.
    """

    # --------------------------------------------------------
    # 1. PREPARACIÓN DEL IPC NACIONAL
    # --------------------------------------------------------

    # Seleccionamos el índice general del IPC
    df_ipc_general = df_ipc_nacional.loc[
        (df_ipc_nacional['grupos_gasto'] == 'indice_general') &
        (df_ipc_nacional['tipo_dato'] == 'indice')
    ].copy()

    # Calculamos el índice medio anual
    ipc_anual = (
        df_ipc_general
        .groupby('ano', as_index=False)
        .agg(
            ipc_medio_anual=('total', 'mean'),
            meses_disponibles=('mes', 'nunique')
        )
        .sort_values('ano')
    )

    # --------------------------------------------------------
    # 2. PREPARACIÓN DE LA ECV NACIONAL
    # --------------------------------------------------------

    # Transformamos los tipos de renta en columnas
    df_ecv_pivot = (
        df_ecv_nacional
        .pivot(
            index='ano',
            columns='tipo_renta',
            values='total'
        )
        .reset_index()
    )

    # Renombramos el año de la encuesta
    df_ecv_pivot = df_ecv_pivot.rename(
        columns={'ano': 'ano_ecv'}
    )

    # Calculamos el año de referencia de los ingresos
    df_ecv_pivot['ano_referencia'] = (
        df_ecv_pivot['ano_ecv'] - 1
    )

    # --------------------------------------------------------
    # 3. INTEGRACIÓN DEL IPC Y LA ECV
    # --------------------------------------------------------

    df_ipc_ecv_nacional = df_ecv_pivot.merge(
        ipc_anual,
        left_on='ano_referencia',
        right_on='ano',
        how='inner'
    )

    # Ordenamos los datos por año de referencia
    df_ipc_ecv_nacional = (
        df_ipc_ecv_nacional
        .sort_values('ano_referencia')
        .reset_index(drop=True)
    )

    # --------------------------------------------------------
    # 4. CÁLCULO DE LA RENTA REAL
    # --------------------------------------------------------

    # Obtenemos el IPC medio anual del año base
    ipc_base = df_ipc_ecv_nacional.loc[
        df_ipc_ecv_nacional['ano_referencia'] == ano_base,
        'ipc_medio_anual'
    ].iloc[0]

    # Calculamos la renta real por unidad de consumo
    df_ipc_ecv_nacional['renta_real'] = (
        df_ipc_ecv_nacional['renta_unidad_consumo']
        * ipc_base
        / df_ipc_ecv_nacional['ipc_medio_anual']
    )

    # Calculamos la renta real por unidad de consumo con alquiler imputado
    df_ipc_ecv_nacional['renta_real_alquiler'] = (
        df_ipc_ecv_nacional['renta_unidad_consumo_alquiler_imputado']
        * ipc_base
        / df_ipc_ecv_nacional['ipc_medio_anual']
    )

    return df_ipc_ecv_nacional


def prepare_ipc_ecv_real_income_inflation_relation(df_ipc_ecv_nacional):
    """
    Prepara la relación entre la inflación general y el crecimiento
    anual de la renta real por unidad de consumo (2008-2024).
    """

    # Seleccionamos las variables necesarias
    df_relacion_real = (
        df_ipc_ecv_nacional[
            [
                'ano_referencia',
                'ipc_medio_anual',
                'renta_unidad_consumo',
                'renta_real'
            ]
        ]
        .copy()
        .sort_values('ano_referencia')
        .reset_index(drop=True)
    )

    # Aseguramos que las variables sean numéricas
    columnas_numericas = [
        'ipc_medio_anual',
        'renta_unidad_consumo',
        'renta_real'
    ]

    df_relacion_real[columnas_numericas] = (
        df_relacion_real[columnas_numericas]
        .apply(pd.to_numeric, errors='coerce')
    )

    # Calculamos la inflación general anual a partir del IPC medio anual
    df_relacion_real['inflacion_general'] = (
        df_relacion_real['ipc_medio_anual']
        .pct_change(fill_method=None) * 100
    )

    # Calculamos el crecimiento anual de la renta real
    df_relacion_real['crecimiento_renta_real'] = (
        df_relacion_real['renta_real']
        .pct_change(fill_method=None) * 100
    )

    # Calculamos también el crecimiento nominal de la renta
    df_relacion_real['crecimiento_renta_nominal'] = (
        df_relacion_real['renta_unidad_consumo']
        .pct_change(fill_method=None) * 100
    )

    # Eliminamos las observaciones sin tasas de crecimiento calculadas
    df_relacion_real = df_relacion_real.dropna(
        subset=[
            'inflacion_general',
            'crecimiento_renta_real'
        ]
    ).reset_index(drop=True)

    # Calculamos la correlación de Pearson
    r, p = stats.pearsonr(
        df_relacion_real['inflacion_general'],
        df_relacion_real['crecimiento_renta_real']
    )

    return df_relacion_real, r, p