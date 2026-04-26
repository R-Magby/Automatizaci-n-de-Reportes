from pathlib import Path

# Directorio raíz del proyecto (2 niveles arriba: src -> proyecto-automatizacion)
BASE_DIR = Path(__file__).resolve().parent.parent

# Rutas de datos
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Archivos de datos específicos
# Por defecto apuntamos al archivo recortado para que puedas probarlo rápidamente
INPUT_CSV = RAW_DATA_DIR / "Numeric_recortado.csv"  
OUTPUT_EXCEL = PROCESSED_DATA_DIR / "Reporte_.xlsx"
