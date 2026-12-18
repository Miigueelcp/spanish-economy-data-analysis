import numpy as np
import pandas as pd

from sklearn.pipeline import Pipeline
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)
from sklearn.base import clone

from xgboost import XGBRegressor

from src.config import PREDICTIONS_DIR

def _guardar_predicciones(df, nombre_archivo):
    """
    Guarda los resultados de las predicciones en formato CSV.
    """

    PREDICTIONS_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(
        PREDICTIONS_DIR / nombre_archivo,
        index=False,
        encoding='utf-8-sig'
    )


def prepare_ipc_ml_data(df_ipc_nacional):
    """
    Prepara la serie temporal mensual del índice general del IPC
    y construye las variables predictoras para los modelos.
    """

    # Seleccionamos el índice general del IPC nacional
    df_ml_ipc = df_ipc_nacional.loc[
        (df_ipc_nacional['ccaa'] == 'nacional') &
        (df_ipc_nacional['grupos_gasto'] == 'indice_general') &
        (df_ipc_nacional['tipo_dato'] == 'indice'),
        ['ano', 'mes', 'total']
    ].copy()

    # Aseguramos el formato numérico
    columnas_numericas = ['ano', 'mes', 'total']

    df_ml_ipc[columnas_numericas] = (
        df_ml_ipc[columnas_numericas]
        .apply(pd.to_numeric, errors='coerce')
    )

    # Ordenamos los datos cronológicamente
    df_ml_ipc = (
        df_ml_ipc
        .sort_values(['ano', 'mes'])
        .reset_index(drop=True)
    )

    # Creamos la variable de fecha
    df_ml_ipc['fecha'] = pd.to_datetime(
        dict(
            year=df_ml_ipc['ano'],
            month=df_ml_ipc['mes'],
            day=1
        )
    )

    # Variable temporal
    df_ml_ipc['t'] = np.arange(len(df_ml_ipc))

    # Variables de estacionalidad mensual
    df_ml_ipc['mes_sin'] = np.sin(
        2 * np.pi * df_ml_ipc['mes'] / 12
    )

    df_ml_ipc['mes_cos'] = np.cos(
        2 * np.pi * df_ml_ipc['mes'] / 12
    )

    # Retardos del IPC
    for lag in [1, 2, 3, 12]:

        df_ml_ipc[f'ipc_lag_{lag}'] = (
            df_ml_ipc['total'].shift(lag)
        )

    # Medias móviles utilizando exclusivamente meses anteriores
    df_ml_ipc['media_movil_3'] = (
        df_ml_ipc['total']
        .shift(1)
        .rolling(3)
        .mean()
    )

    df_ml_ipc['media_movil_12'] = (
        df_ml_ipc['total']
        .shift(1)
        .rolling(12)
        .mean()
    )

    # Variables predictoras
    variables_numericas = [
        't',
        'mes_sin',
        'mes_cos',
        'ipc_lag_1',
        'ipc_lag_2',
        'ipc_lag_3',
        'ipc_lag_12',
        'media_movil_3',
        'media_movil_12'
    ]

    # Eliminamos las observaciones iniciales sin retardos disponibles
    df_modelo_ipc = (
        df_ml_ipc
        .dropna(subset=variables_numericas + ['total'])
        .reset_index(drop=True)
    )

    return df_ml_ipc, df_modelo_ipc, variables_numericas


def train_evaluate_ipc_models(
    df_modelo_ipc,
    variables_numericas,
    n_test=12
):
    """
    Entrena y evalúa Regresión Lineal, Random Forest y XGBoost
    utilizando los últimos meses como conjunto de test.
    """

    # Definimos las variables predictoras y la variable objetivo
    X = df_modelo_ipc[variables_numericas]
    y = df_modelo_ipc['total']

    # División cronológica entre entrenamiento y test
    X_train = X.iloc[:-n_test]
    X_test = X.iloc[-n_test:]

    y_train = y.iloc[:-n_test]
    y_test = y.iloc[-n_test:]

    # Mostramos los periodos de entrenamiento y test
    print('\nPeriodos de entrenamiento:')
    print(
        df_modelo_ipc['fecha'].iloc[0],
        '-',
        df_modelo_ipc['fecha'].iloc[-n_test - 1]
    )

    print('\nPeriodo de test:')
    print(
        df_modelo_ipc['fecha'].iloc[-n_test],
        '-',
        df_modelo_ipc['fecha'].iloc[-1]
    )

    # Definimos los modelos
    modelos = {
        'Regresión lineal': LinearRegression(),

        'Random Forest': RandomForestRegressor(
            n_estimators=300,
            min_samples_leaf=3,
            random_state=42,
            n_jobs=1
        ),

        'XGBoost': XGBRegressor(
            n_estimators=300,
            max_depth=3,
            learning_rate=0.1,
            random_state=42
        )
    }

    resultados = []
    modelos_entrenados = {}

    # Entrenamos y evaluamos cada modelo
    for nombre, algoritmo in modelos.items():

        pipeline = Pipeline(
            steps=[
                ('modelo', algoritmo)
            ]
        )

        # Entrenamiento
        pipeline.fit(X_train, y_train)

        # Predicciones en el conjunto de test
        predicciones = pipeline.predict(X_test)

        # Métricas de evaluación
        mae = mean_absolute_error(y_test, predicciones)

        rmse = np.sqrt(
            mean_squared_error(y_test, predicciones)
        )

        r2 = r2_score(y_test, predicciones)

        resultados.append({
            'Modelo': nombre,
            'MAE': mae,
            'RMSE': rmse,
            'R2': r2
        })

        modelos_entrenados[nombre] = pipeline

    # Comparamos los resultados
    df_resultados_ipc = (
        pd.DataFrame(resultados)
        .sort_values('MAE')
        .reset_index(drop=True)
    )

    # Seleccionamos el modelo con menor MAE
    mejor_modelo_nombre = df_resultados_ipc.iloc[0]['Modelo']
    mejor_modelo = modelos_entrenados[mejor_modelo_nombre]

    # Obtenemos sus predicciones en el conjunto de test
    predicciones_mejor_modelo = mejor_modelo.predict(X_test)

    # Construimos el DataFrame de comparación
    resultados_test = pd.DataFrame({
        'fecha': df_modelo_ipc['fecha'].iloc[-n_test:].to_numpy(),
        'ipc_real': y_test.to_numpy(),
        'ipc_predicho': predicciones_mejor_modelo
    })

    # Calculamos el error de predicción
    resultados_test['error'] = (
        resultados_test['ipc_real'] -
        resultados_test['ipc_predicho']
    )


    # Guardamos las métricas de evaluación de los modelos
    _guardar_predicciones(
        df_resultados_ipc,
        'ml_ipc_evaluacion_modelos.csv'
    )

    # Guardamos la comparación entre los valores reales y predichos
    _guardar_predicciones(
        resultados_test,
        'ml_ipc_resultados_test.csv'
    )

    return (
        df_resultados_ipc,
        resultados_test,
        modelos_entrenados,
        mejor_modelo_nombre
    )


def forecast_future_ipc(
    df_ml_ipc,
    df_modelo_ipc,
    variables_numericas,
    periods=3,
    modelo=None):
    """
    Entrena una regresión lineal con toda la información disponible
    y realiza predicciones recursivas del IPC para los próximos meses.
    """

    # Definimos las variables predictoras y la variable objetivo
    X_completo = df_modelo_ipc[variables_numericas]
    y_completo = df_modelo_ipc['total']

    # Si no se proporciona un modelo, utilizamos regresión lineal
    if modelo is None:
        modelo_final = LinearRegression()
    else:
        modelo_final = clone(modelo)

    # Entrenamos el modelo definitivo con todos los datos disponibles
    modelo_final.fit(X_completo, y_completo)

    # Obtenemos la última fecha disponible
    ultima_fecha = df_ml_ipc['fecha'].max()

    # Generamos los siguientes meses
    fechas_futuras = pd.date_range(
        start=ultima_fecha + pd.offsets.MonthBegin(1),
        periods=periods,
        freq='MS'
    )

    # Guardamos el histórico del IPC
    historial_ipc = df_ml_ipc.sort_values('fecha')['total'].tolist()

    # Definimos el siguiente valor de la variable temporal
    t_siguiente = df_ml_ipc['t'].max() + 1

    predicciones_futuras = []

    # Realizamos las predicciones mes a mes
    for fecha in fechas_futuras:

        mes = fecha.month

        # Construimos las variables predictoras
        X_futuro = pd.DataFrame([{
            't': t_siguiente,

            'mes_sin': np.sin(2 * np.pi * mes / 12),
            'mes_cos': np.cos(2 * np.pi * mes / 12),

            'ipc_lag_1': historial_ipc[-1],
            'ipc_lag_2': historial_ipc[-2],
            'ipc_lag_3': historial_ipc[-3],
            'ipc_lag_12': historial_ipc[-12],

            'media_movil_3': np.mean(historial_ipc[-3:]),
            'media_movil_12': np.mean(historial_ipc[-12:])
        }], columns=variables_numericas)

        # Predecimos el IPC
        prediccion = modelo_final.predict(X_futuro)[0]

        # Guardamos el resultado
        predicciones_futuras.append({
            'fecha': fecha,
            'ano': fecha.year,
            'mes': fecha.month,
            'ipc_predicho': prediccion
        })

        # Incorporamos la predicción al histórico
        historial_ipc.append(prediccion)

        # Avanzamos el índice temporal
        t_siguiente += 1

    df_predicciones_futuras = pd.DataFrame(predicciones_futuras)

    
    # Guardamos las predicciones mensuales futuras del IPC
    _guardar_predicciones(
        df_predicciones_futuras,
        'ml_ipc_predicciones_futuras.csv'
    )

    return df_predicciones_futuras


def prepare_ipc_2026_forecast_summary(
    df_ml_ipc,
    df_predicciones_futuras):
    """
    Calcula el IPC medio anual estimado de 2026, su variación respecto
    a 2025 y las variaciones interanuales de los meses observados
    y predichos.
    """

    # Obtenemos la última fecha observada
    ultima_fecha = df_ml_ipc['fecha'].max()

    # Seleccionamos los valores observados de 2026
    ipc_real_2026 = df_ml_ipc.loc[
        df_ml_ipc['ano'] == 2026,
        'total'
    ]

    # Seleccionamos los valores predichos de 2026
    ipc_predicho_2026 = df_predicciones_futuras.loc[
        df_predicciones_futuras['ano'] == 2026,
        'ipc_predicho'
    ]

    # Combinamos los valores observados y predichos
    valores_2026 = pd.concat(
        [ipc_real_2026, ipc_predicho_2026],
        ignore_index=True
    )

    # Comprobamos que disponemos de los doce meses
    if len(valores_2026) != 12:
        raise ValueError(
            'Para calcular la media anual estimada de 2026 '
            f'se necesitan 12 valores mensuales. Se han encontrado {len(valores_2026)}.'
        )

    # Calculamos el índice medio anual estimado
    ipc_medio_2026 = valores_2026.mean()

    # Obtenemos el índice medio anual de 2025
    ipc_medio_2025 = df_ml_ipc.loc[
        df_ml_ipc['ano'] == 2025,
        'total'
    ].mean()

    # Calculamos la variación del índice medio anual respecto a 2025
    variacion_ipc_2026 = (
        (ipc_medio_2026 / ipc_medio_2025) - 1
    ) * 100

    # --------------------------------------------------------
    # SERIE HISTÓRICA Y PREDICCIONES
    # --------------------------------------------------------

    df_serie_completa = pd.concat([
        df_ml_ipc[['fecha', 'total']],

        df_predicciones_futuras[
            ['fecha', 'ipc_predicho']
        ].rename(columns={'ipc_predicho': 'total'})

    ], ignore_index=True)

    df_serie_completa = (
        df_serie_completa
        .sort_values('fecha')
        .drop_duplicates(subset='fecha', keep='last')
        .reset_index(drop=True)
    )

    # Calculamos la variación interanual
    df_serie_completa['var_interanual'] = (
        df_serie_completa['total']
        .pct_change(12, fill_method=None) * 100
    )

    # Separamos los valores observados de 2026
    df_2026_inter = df_serie_completa.loc[
        (df_serie_completa['fecha'] >= pd.Timestamp('2026-01-01')) &
        (df_serie_completa['fecha'] <= ultima_fecha)
    ].copy()

    # Separamos los valores predichos de 2026
    df_pred_inter = df_serie_completa.loc[
        (df_serie_completa['fecha'] > ultima_fecha) &
        (df_serie_completa['fecha'].dt.year == 2026)
    ].copy()


    # Guardamos los valores observados y predichos de 2026
    df_resumen_2026 = pd.concat([
        df_2026_inter.assign(tipo='Observado'),
        df_pred_inter.assign(tipo='Predicho')
    ], ignore_index=True)

    _guardar_predicciones(
        df_resumen_2026,
        'ml_ipc_resumen_2026.csv'
    )

    # Guardamos los indicadores anuales estimados de 2026
    df_indicadores_2026 = pd.DataFrame([{
        'ipc_medio_2026': ipc_medio_2026,
        'variacion_ipc_2026': variacion_ipc_2026
    }])

    _guardar_predicciones(
        df_indicadores_2026,
        'ml_ipc_indicadores_anuales_2026.csv'
    )

    return {
        'ipc_medio_2026': ipc_medio_2026,
        'variacion_ipc_2026': variacion_ipc_2026,
        'df_2026_inter': df_2026_inter,
        'df_pred_inter': df_pred_inter
    }


def prepare_ipc_2027_forecast_summary(
    df_ml_ipc,
    df_predicciones_futuras_ipc):
    """
    Prepara las predicciones del IPC de 2026 y 2027 y calcula
    las medias anuales estimadas y las variaciones interanuales.
    """

    # --------------------------------------------------------
    # 1. SEPARAMOS LAS PREDICCIONES DE 2026 Y 2027
    # --------------------------------------------------------

    df_pred_2026 = df_predicciones_futuras_ipc.loc[
        df_predicciones_futuras_ipc['ano'] == 2026
    ].copy()

    df_pred_2027 = (
        df_predicciones_futuras_ipc.loc[
            df_predicciones_futuras_ipc['ano'] == 2027
        ]
        .copy()
        .sort_values('fecha')
        .reset_index(drop=True)
    )

    # --------------------------------------------------------
    # 2. CALCULAMOS LA MEDIA ANUAL ESTIMADA DE 2026
    # --------------------------------------------------------

    # Valores reales disponibles de 2026
    ipc_real_2026 = df_ml_ipc.loc[
        df_ml_ipc['ano'] == 2026,
        'total'
    ]

    # Combinamos los valores observados y predichos
    ipc_completo_2026 = pd.concat(
        [
            ipc_real_2026,
            df_pred_2026['ipc_predicho']
        ],
        ignore_index=True
    )

    if len(ipc_completo_2026) != 12:
        raise ValueError(
            'Para calcular la media anual de 2026 '
            f'se necesitan 12 valores. Se han encontrado {len(ipc_completo_2026)}.'
        )

    ipc_medio_2026 = ipc_completo_2026.mean()

    # --------------------------------------------------------
    # 3. CALCULAMOS LA MEDIA ANUAL ESTIMADA DE 2027
    # --------------------------------------------------------

    if len(df_pred_2027) != 12:
        raise ValueError(
            'Se necesitan 12 predicciones para 2027. '
            f'Se han encontrado {len(df_pred_2027)}.'
        )

    ipc_medio_2027 = df_pred_2027['ipc_predicho'].mean()

    # Variación de la media anual respecto a 2026
    variacion_ipc_2027 = (
        (ipc_medio_2027 / ipc_medio_2026) - 1
    ) * 100

    # --------------------------------------------------------
    # 4. CALCULAMOS LA VARIACIÓN INTERANUAL DE 2027
    # --------------------------------------------------------

    # Combinamos los valores observados de 2026 y las predicciones
    df_serie_2026_2027 = pd.concat(
        [
            df_ml_ipc.loc[
                df_ml_ipc['ano'] == 2026,
                ['fecha', 'total']
            ].rename(columns={'total': 'ipc'}),

            df_predicciones_futuras_ipc[
                ['fecha', 'ipc_predicho']
            ].rename(columns={'ipc_predicho': 'ipc'})
        ],
        ignore_index=True
    )

    df_serie_2026_2027 = (
        df_serie_2026_2027
        .sort_values('fecha')
        .drop_duplicates(subset='fecha', keep='last')
        .reset_index(drop=True)
    )

    # Variación interanual respecto al mismo mes del año anterior
    df_serie_2026_2027['var_interanual'] = (
        df_serie_2026_2027['ipc']
        .pct_change(12, fill_method=None) * 100
    )

    # Seleccionamos exclusivamente 2027
    df_2027_inter = (
        df_serie_2026_2027.loc[
            df_serie_2026_2027['fecha'].dt.year == 2027
        ]
        .copy()
        .reset_index(drop=True)
    )


    # Guardamos las predicciones mensuales de 2027
    _guardar_predicciones(
        df_2027_inter,
        'ml_ipc_resumen_2027.csv'
    )

    # Guardamos los indicadores anuales estimados de 2026 y 2027
    df_indicadores_anuales = pd.DataFrame([
        {
            'ano': 2026,
            'ipc_medio': ipc_medio_2026
        },
        {
            'ano': 2027,
            'ipc_medio': ipc_medio_2027,
            'variacion_respecto_2026': variacion_ipc_2027
        }
    ])

    _guardar_predicciones(
        df_indicadores_anuales,
        'ml_ipc_indicadores_anuales_2026_2027.csv'
    )

    return {
        'df_pred_2026': df_pred_2026,
        'df_pred_2027': df_pred_2027,
        'ipc_medio_2026': ipc_medio_2026,
        'ipc_medio_2027': ipc_medio_2027,
        'variacion_ipc_2027': variacion_ipc_2027,
        'df_2027_inter': df_2027_inter
    }