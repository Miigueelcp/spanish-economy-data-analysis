import os

from dotenv import load_dotenv
from sqlalchemy.engine import URL

from src.config import PROJECT_ROOT


def get_mysql_url(database=None):
    """
    Construye la URL de conexión a MySQL utilizando las credenciales
    almacenadas en el archivo .env.
    """

    # Cargamos las variables de entorno
    load_dotenv(PROJECT_ROOT / '.env')

    usuario = os.getenv('MYSQL_USER')
    contrasena = os.getenv('MYSQL_PASSWORD', '')
    host = os.getenv('MYSQL_HOST')
    puerto = os.getenv('MYSQL_PORT')

    # Comprobamos la configuración necesaria
    configuracion = {
        'MYSQL_USER': usuario,
        'MYSQL_HOST': host,
        'MYSQL_PORT': puerto
    }

    variables_faltantes = [
        variable
        for variable, valor in configuracion.items()
        if not valor
    ]

    if variables_faltantes:
        raise ValueError(
            f'Faltan variables de configuración de MySQL: {variables_faltantes}'
        )

    # Construimos la URL
    return URL.create(
        drivername='mysql+pymysql',
        username=usuario,
        password=contrasena,
        host=host,
        port=int(puerto),
        database=database
    )