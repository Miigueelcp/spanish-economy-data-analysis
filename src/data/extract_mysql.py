import pandas as pd

from sqlalchemy import create_engine, text

from src.config import PROJECT_ROOT
from src.data.mysql_connection import get_mysql_url


def extract_joined_datasets_from_mysql():
    """
    Ejecuta las consultas de unión de IPC-EPF e IPC-ECV
    almacenadas en la carpeta sql y devuelve los DataFrames.
    """

    # Localizamos los archivos SQL
    ruta_sql = PROJECT_ROOT / 'sql'

    query_ipc_epf = (ruta_sql / 'base_ipc_epf.sql').read_text(
        encoding='utf-8'
    )

    query_ipc_ecv = (ruta_sql / 'base_ipc_ecv.sql').read_text(
        encoding='utf-8'
    )

    # Creamos los motores de conexión
    engine_ipc_epf = create_engine(
        get_mysql_url(database='base_ipc_epf')
    )

    engine_ipc_ecv = create_engine(
        get_mysql_url(database='base_ipc_ecv')
    )

    try:

        # ----------------------------------------------------
        # EXTRACCIÓN DE IPC + EPF
        # ----------------------------------------------------

        print('\nExtrayendo la vista IPC + EPF desde MySQL...\n')

        df_tabla_ipc_epf = pd.read_sql_query(
            sql=text(query_ipc_epf),
            con=engine_ipc_epf
        )

        print(
            'Datos IPC + EPF extraídos correctamente:',
            df_tabla_ipc_epf.shape
        )

        print(df_tabla_ipc_epf.head())

        # ----------------------------------------------------
        # EXTRACCIÓN DE IPC + ECV
        # ----------------------------------------------------

        print('\nExtrayendo la vista IPC + ECV desde MySQL...\n')

        df_tabla_ipc_ecv = pd.read_sql_query(
            sql=text(query_ipc_ecv),
            con=engine_ipc_ecv
        )

        print(
            'Datos IPC + ECV extraídos correctamente:',
            df_tabla_ipc_ecv.shape
        )

        print(df_tabla_ipc_ecv.head())

        return df_tabla_ipc_epf, df_tabla_ipc_ecv

    finally:

        # Cerramos las conexiones
        engine_ipc_epf.dispose()
        engine_ipc_ecv.dispose()