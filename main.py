import sys
from pathlib import Path

# Añadimos el directorio raíz al PATH para poder importar los módulos
# aunque ejecutemos desde la raíz o desde src/
sys.path.append(str(Path(__file__).resolve().parent.parent))

from src.logger import logger
from src.config import INPUT_CSV, OUTPUT_EXCEL
from src.etl import load_data, limpieza, validacion_estructural, generar_reporte

def main():
    """
    Función principal que orquesta el pipeline completo:
    1. Carga de datos
    2. Limpieza de datos (tipos y duplicados)
    3. Validación estructural frente al archivo original
    4. Generación de reporte final en formato Excel con gráficos
    """
    logger.info("=== Iniciando proceso de automatización de reportes ===")
    
    # 1. Cargar datos
    df = load_data(INPUT_CSV)
    
    if df is not None:
        # 2. Limpieza
        df_limpio = limpieza(df)
        
        # 3. Validación
        validacion_estructural(df_limpio, INPUT_CSV)
        
        # 4. Reporte
        generar_reporte(df_limpio, OUTPUT_EXCEL)
        
    logger.info("=== Proceso finalizado ===")

if __name__ == "__main__":
    main()
