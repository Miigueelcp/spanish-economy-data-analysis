# ============================================================
# CARGA DE DATOS DEL INE
# ============================================================

import pandas as pd

from src.config import DATA_DIR


# ------------------------------------------------------------
# 1. DEFINICIÓN DE LOS ARCHIVOS
# ------------------------------------------------------------

DATA_FILES = {
    'IPC': DATA_DIR / (
        "Índices por comunidades autónomas general y de grupos ECOICOP.csv"
    ),

    'EPF': DATA_DIR / (
        "Gasto medio por hogar, gasto medio por persona y distribución "
        "del gasto (porcentajes verticales y horizontales) por grupos "
        "de gasto y por quintiles de gasto.csv"
    ),

    'ECV': DATA_DIR / (
        "Renta por persona y unidad consumo por comunidades autónomas.csv"
    )
}


# ------------------------------------------------------------
# 2. COMPROBACIÓN Y CARGA DE LOS ARCHIVOS
# ------------------------------------------------------------

def load_datasets():

    """
    Carga los archivos originales del IPC, EPF y ECV.

    Returns:
        dict: Diccionario con los tres DataFrames.
    """

    # Comprobamos que existen los archivos
    for nombre, archivo in DATA_FILES.items():

        if not archivo.exists():

            raise FileNotFoundError(
                f'No se encuentra el archivo de {nombre}: {archivo}'
            )

    # Cargamos los archivos CSV
    df_ipc = pd.read_csv(
        DATA_FILES['IPC'],
        sep=';',
        encoding='utf-8-sig'
    )

    df_epf = pd.read_csv(
        DATA_FILES['EPF'],
        sep=';',
        encoding='utf-8-sig'
    )

    df_ecv = pd.read_csv(
        DATA_FILES['ECV'],
        sep=';',
        encoding='utf-8-sig',
        thousands='.'
    )

    # Devolvemos los DataFrames
    return {
        'IPC': df_ipc,
        'EPF': df_epf,
        'ECV': df_ecv
    }