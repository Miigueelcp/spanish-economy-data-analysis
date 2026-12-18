
# ============================================================
# CONFIGURACIÓN GENERAL DEL PROYECTO
# ============================================================

from pathlib import Path


# Directorio raíz del proyecto
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Directorio de datos
DATA_DIR = PROJECT_ROOT / 'data'

# Directorio de resultados
OUTPUT_DIR = PROJECT_ROOT / 'outputs'

# Directorio de gráficos
FIGURES_DIR = OUTPUT_DIR / 'figures'

# Directorio de predicciones
PREDICTIONS_DIR = OUTPUT_DIR / 'predictions'

# Autor del proyecto
AUTHOR_NAME = ''
