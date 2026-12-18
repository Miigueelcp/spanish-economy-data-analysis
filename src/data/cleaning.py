
# ============================================================
# LIMPIEZA Y TRANSFORMACIÓN DE LOS DATOS DEL INE
# ============================================================

import pandas as pd


# ------------------------------------------------------------
# 1. DICCIONARIOS DE HOMOGENEIZACIÓN
# ------------------------------------------------------------

# Grupos de consumo comunes al IPC y EPF
MAPA_GRUPOS_GASTO = {
    'indice_general': 'indice_general',
    'alimentos_y_bebidas_no_alcoholicas': 'alimentos_bebidas',
    'bebidas_alcoholicas_y_tabaco': 'alcohol_tabaco',
    'bebidas_alcoholicas_tabaco_y_estupefacientes': 'alcohol_tabaco',
    'vestido_y_calzado': 'vestido_calzado',
    'vivienda_agua_electricidad_gas_y_otros_combustibles': 'vivienda_suministros',
    'muebles_articulos_del_hogar_y_articulos_para_el_mantenimiento_corriente_del_hogar': 'muebles_hogar',
    'informacion_y_comunicaciones': 'informacion_comunicaciones',
    'actividades_recreativas_deporte_y_cultura': 'ocio_deporte_cultura',
    'restaurantes_y_servicios_de_alojamiento': 'restauracion_alojamiento',
    'seguros_y_servicios_financieros': 'seguros_finanzas',
    'cuidado_personal_proteccion_social_y_bienes_y_servicios_diversos': 'cuidado_personal_otros',
    'servicios_de_educacion': 'educacion',
    'ensenanza': 'educacion'
}


# Tipos de datos del IPC
MAPA_TIPO_DATO = {
    'variacion_en_lo_que_va_de_ano': 'variacion_anual_acumulada'
}


# Tipos de gasto de la EPF
MAPA_TIPO_GASTO = {
    'gasto_medio_por_hogar': 'gasto_hogar',
    'gasto_medio_por_persona': 'gasto_persona',
    'distribucion_porcentajes_verticales': 'distribucion_verticales',
    'distribucion_porcentajes_horizontales': 'distribucion_horizontales'
}


# Tipos de renta de la ECV
MAPA_TIPO_RENTA = {
    'renta_neta_media_por_persona': 'renta_neta_persona',
    'renta_media_por_unidad_de_consumo': 'renta_unidad_consumo',
    'renta_media_por_persona_con_alquiler_imputado': 'renta_persona_alquiler_imputado',
    'renta_media_por_unidad_de_consumo_con_alquiler_imputado': 'renta_unidad_consumo_alquiler_imputado'
}


# ------------------------------------------------------------
# 2. FUNCIONES AUXILIARES DE LIMPIEZA
# ------------------------------------------------------------

def _normalizar_columnas(df):

    """
    Normaliza los nombres de las columnas:
    minúsculas, sin acentos y con guiones bajos.
    """

    df = df.copy()

    df.columns = (
        df.columns
        .str.lower()
        .str.normalize('NFKD')
        .str.encode('ascii', errors='ignore')
        .str.decode('utf-8')
        .str.replace(r'\s+', '_', regex=True)
        .str.replace(r'[^a-z0-9_]', '', regex=True)
    )

    return df


def _normalizar_texto(df):

    """
    Normaliza las variables de texto:
    minúsculas, sin acentos, espacios sustituidos
    por guiones bajos y eliminación de paréntesis.
    """

    df = df.copy()

    columnas_texto = df.select_dtypes(
        include=['object', 'string']
    ).columns

    for col in columnas_texto:

        df[col] = (
            df[col]
            .astype('string')
            .str.lower()
            .str.normalize('NFKD')
            .str.encode('ascii', errors='ignore')
            .str.decode('utf-8')
            .str.strip()
            .str.replace(r'[()]', '', regex=True)
            .str.replace(r'\s+', '_', regex=True)
        )

    return df


def _limpiar_codigos_y_puntuacion(df):

    """
    Elimina códigos numéricos iniciales y homogeneiza
    los separadores de las categorías.
    """

    df = df.copy()

    columnas_codigo = [
    'comunidades_y_ciudades_autonomas',
    'grupos_ecoicop_ver2',
    'grupos_de_gasto_2_digitos'
    ]   

    for columna in columnas_codigo:

        if columna in df.columns:

            df[columna] = (
                df[columna]
                .str.replace(r'^\d+_?', '', regex=True)
                .str.strip('_')
            )

    columnas_grupos = [
        'comunidades_y_ciudades_autonomas',
        'grupos_ecoicop_ver2',
        'grupos_de_gasto_2_digitos'
    ]

    for columna in columnas_grupos:

        if columna in df.columns:

            df[columna] = (
                df[columna]
                .str.replace(r'[,-]', '_', regex=True)
                .str.replace(r'_+', '_', regex=True)
                .str.strip('_')
            )

    return df


def _convertir_total(df, formato):

    """
    Convierte la columna total a formato numérico.

    Formatos:
        ipc: coma como separador decimal.
        epf: coma como separador de miles.
        ecv: punto como separador de miles.
    """

    df = df.copy()

    valores = df['total'].astype('string').str.strip()

    if formato == 'ipc':
        valores = valores.str.replace(',', '.', regex=False)

    elif formato == 'epf':
        valores = valores.str.replace(',', '', regex=False)

    elif formato == 'ecv':
        valores = valores.str.replace('.', '', regex=False)

    df['total'] = pd.to_numeric(
        valores,
        errors='coerce'
    )

    return df


# ------------------------------------------------------------
# 3. LIMPIEZA DEL IPC
# ------------------------------------------------------------

def clean_ipc(df_ipc):

    """
    Limpia y transforma el conjunto de datos del IPC.
    """

    df = _normalizar_columnas(df_ipc)

    df = _normalizar_texto(df)

    df = _limpiar_codigos_y_puntuacion(df)

    # Convertimos la variable total a numérica
    df = _convertir_total(df, formato='ipc')

    # Renombramos las columnas
    mapa_columnas = {
        'comunidades_y_ciudades_autonomas': 'ccaa',
        'grupos_ecoicop_ver2': 'grupos_gasto',
        'tipo_de_dato': 'tipo_dato'
    }

    df = df.rename(columns=mapa_columnas)

    # Homogeneizamos los grupos de consumo
    df['grupos_gasto'] = (
        df['grupos_gasto']
        .replace(MAPA_GRUPOS_GASTO)
    )

    # Homogeneizamos los tipos de dato
    df['tipo_dato'] = (
        df['tipo_dato']
        .replace(MAPA_TIPO_DATO)
    )

    # Separamos el periodo en año y mes
    df['ano'] = df['periodo'].str[:4].astype(int)
    df['mes'] = df['periodo'].str[-2:].astype(int)

    # Eliminamos la columna original del periodo
    df = df.drop(columns=['periodo'])

    return df.reset_index(drop=True)


# ------------------------------------------------------------
# 4. LIMPIEZA DE LA EPF
# ------------------------------------------------------------

def clean_epf(df_epf):

    """
    Limpia y transforma el conjunto de datos de la EPF.
    """

    df = _normalizar_columnas(df_epf)

    df = _normalizar_texto(df)

    df = _limpiar_codigos_y_puntuacion(df)

    # Convertimos la variable total a numérica
    df = _convertir_total(df, formato='epf')

    # Renombramos las columnas
    mapa_columnas = {
        'gastos_medios_y_distribucion_porcentual': 'tipo_gasto',
        'quintil_de_gasto': 'quintil',
        'grupos_de_gasto_2_digitos': 'grupos_gasto'
    }

    # Contemplamos las dos posibles grafías de la columna temporal
    if 'period' in df.columns:
        mapa_columnas['period'] = 'ano'
    elif 'periodo' in df.columns:
        mapa_columnas['periodo'] = 'ano'

    df = df.rename(columns=mapa_columnas)

    # Homogeneizamos los grupos de consumo
    df['grupos_gasto'] = (
        df['grupos_gasto']
        .replace(MAPA_GRUPOS_GASTO)
    )

    # Homogeneizamos los tipos de gasto
    df['tipo_gasto'] = (
        df['tipo_gasto']
        .replace(MAPA_TIPO_GASTO)
    )

    # Convertimos el año a entero
    if 'ano' in df.columns:
        df['ano'] = pd.to_numeric(
            df['ano'],
            errors='raise'
        ).astype(int)

    return df.reset_index(drop=True)


# ------------------------------------------------------------
# 5. LIMPIEZA DE LA ECV
# ------------------------------------------------------------

def clean_ecv(df_ecv):

    """
    Limpia y transforma el conjunto de datos de la ECV.
    """

    df = _normalizar_columnas(df_ecv)

    df = _normalizar_texto(df)

    df = _limpiar_codigos_y_puntuacion(df)

    # Convertimos la variable total a numérica
    df = _convertir_total(df, formato='ecv')

    # Renombramos las columnas
    mapa_columnas = {
        'comunidades_y_ciudades_autonomas': 'ccaa',
        'renta_anual_neta_media_por_persona_y_por_unidad_de_consumo': 'tipo_renta',
        'periodo': 'ano'
    }

    df = df.rename(columns=mapa_columnas)

    # Homogeneizamos los tipos de renta
    df['tipo_renta'] = (
        df['tipo_renta']
        .replace(MAPA_TIPO_RENTA)
    )

    # Convertimos el año a entero
    df['ano'] = pd.to_numeric(
        df['ano'],
        errors='raise'
    ).astype(int)

    return df.reset_index(drop=True)


# ------------------------------------------------------------
# 6. LIMPIEZA COMPLETA Y SEPARACIÓN DE LOS DATASETS
# ------------------------------------------------------------

def clean_datasets(dataframes):

    """
    Limpia los tres conjuntos de datos del INE y los separa
    según su ámbito nacional o desglosado.

    Args:
        dataframes (dict): Diccionario con los DataFrames
                           originales del IPC, EPF y ECV.

    Returns:
        dict: Diccionario con los DataFrames limpios.
    """

    # Limpiamos individualmente cada conjunto
    df_ipc = clean_ipc(dataframes['IPC'])
    df_epf = clean_epf(dataframes['EPF'])
    df_ecv = clean_ecv(dataframes['ECV'])

    # --------------------------------------------------------
    # SEPARACIÓN DEL IPC
    # --------------------------------------------------------

    df_ipc_nacional = df_ipc.loc[
        df_ipc['ccaa'] == 'nacional'
    ].copy()

    df_ipc_ccaa = df_ipc.loc[
        df_ipc['ccaa'] != 'nacional'
    ].copy()

    # --------------------------------------------------------
    # SEPARACIÓN DE LA ECV
    # --------------------------------------------------------

    df_ecv_nacional = df_ecv.loc[
        df_ecv['ccaa'] == 'total_nacional'
    ].copy()

    df_ecv_ccaa = df_ecv.loc[
        df_ecv['ccaa'] != 'total_nacional'
    ].copy()

    # --------------------------------------------------------
    # SEPARACIÓN DE LA EPF
    # --------------------------------------------------------

    df_epf_total = df_epf.loc[
        df_epf['quintil'] == 'total'
    ].copy()

    df_epf_quintiles = df_epf.loc[
        df_epf['quintil'] != 'total'
    ].copy()

    # Devolvemos todos los DataFrames
    return {
        'ipc': df_ipc,
        'epf': df_epf,
        'ecv': df_ecv,

        'ipc_nacional': df_ipc_nacional,
        'ipc_ccaa': df_ipc_ccaa,

        'ecv_nacional': df_ecv_nacional,
        'ecv_ccaa': df_ecv_ccaa,

        'epf_total': df_epf_total,
        'epf_quintiles': df_epf_quintiles
    }
