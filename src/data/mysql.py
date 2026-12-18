from sqlalchemy import create_engine, text

from src.data.mysql_connection import get_mysql_url


def export_datasets_to_mysql(
    df_ipc_nacional,
    df_epf_quintiles,
    df_ipc_ccaa,
    df_ecv_ccaa
):
    """
    Crea las bases de datos de IPC-EPF e IPC-ECV en MySQL
    y exporta los DataFrames correspondientes.
    """
    # Construimos la URL de conexión al servidor
    cadena_servidor = get_mysql_url()

    engine_servidor = create_engine(cadena_servidor)

    # Definimos las bases de datos
    nombre_bd_ipc_epf = 'base_ipc_epf'
    nombre_bd_ipc_ecv = 'base_ipc_ecv'

    motores = {}

    try:

        # Creamos las bases de datos en MySQL
        print('\nConectando a MySQL y preparando las bases de datos...\n')

        with engine_servidor.connect() as conexion:

            conexion.execution_options(
                isolation_level='AUTOCOMMIT'
            )

            conexion.execute(
                text(
                    f"""
                    CREATE DATABASE IF NOT EXISTS `{nombre_bd_ipc_epf}`
                    CHARACTER SET utf8mb4
                    COLLATE utf8mb4_unicode_ci
                    """
                )
            )

            print(f"Base de datos '{nombre_bd_ipc_epf}' lista.")

            conexion.execute(
                text(
                    f"""
                    CREATE DATABASE IF NOT EXISTS `{nombre_bd_ipc_ecv}`
                    CHARACTER SET utf8mb4
                    COLLATE utf8mb4_unicode_ci
                    """
                )
            )

            print(f"Base de datos '{nombre_bd_ipc_ecv}' lista.")

        # Creamos los motores conectados a cada base de datos
        motores['ipc_epf'] = create_engine(
            cadena_servidor.set(database=nombre_bd_ipc_epf)
        )

        motores['ipc_ecv'] = create_engine(
            cadena_servidor.set(database=nombre_bd_ipc_ecv)
        )

        # ----------------------------------------------------
        # EXPORTACIÓN DE IPC Y EPF
        # ----------------------------------------------------

        print('\nExportando datos a base_ipc_epf...')

        print('Exportando la tabla IPC...')

        df_ipc_nacional.to_sql(
            name='ipc',
            con=motores['ipc_epf'],
            if_exists='replace',
            index=False
        )

        print('Exportando la tabla EPF...')

        df_epf_quintiles.to_sql(
            name='epf',
            con=motores['ipc_epf'],
            if_exists='replace',
            index=False
        )

        # ----------------------------------------------------
        # EXPORTACIÓN DE IPC Y ECV
        # ----------------------------------------------------

        print('\nExportando datos a base_ipc_ecv...')

        print('Exportando la tabla IPC...')

        df_ipc_ccaa.to_sql(
            name='ipc',
            con=motores['ipc_ecv'],
            if_exists='replace',
            index=False
        )

        print('Exportando la tabla ECV...')

        df_ecv_ccaa.to_sql(
            name='ecv',
            con=motores['ipc_ecv'],
            if_exists='replace',
            index=False
        )

        print('\nDatos exportados a MySQL con éxito.\n')

    finally:

        # Cerramos las conexiones
        for motor in motores.values():
            motor.dispose()

        engine_servidor.dispose()