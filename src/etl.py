import os
import csv
import numpy as np
import pandas as pd
from openpyxl.chart import BarChart, Reference

# Importamos el logger desde nuestro módulo
from src.logger import logger

def comprobar_existencia(file_path):
    """
    Verifica si el archivo especificado existe en el sistema de archivos.
    """
    if not os.path.isfile(file_path):
        logger.error(f"El archivo {file_path} no existe")
        return False
    return True

def detectar_sep(file_path):
    """
    Detecta automáticamente el separador de un archivo CSV (.csv).
    """
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        sample = f.read(5000)
        sniffer = csv.Sniffer()
        dialect = sniffer.sniff(sample)
        return dialect.delimiter

def load_data(file_path):
    """
    Carga los datos de un archivo (Excel o CSV) en un DataFrame de pandas.
    """
    if not comprobar_existencia(file_path):
        return None
        
    ext = os.path.splitext(file_path)[1].lower()

    try:
        if ext == '.xlsx':
            try:
                df = pd.read_excel(file_path, engine='openpyxl')
                logger.info(f"Archivo Excel cargado exitosamente: {file_path} (UTF-8)")
            except UnicodeDecodeError:
                df = pd.read_excel(file_path, engine='openpyxl')
                logger.info(f"Archivo Excel cargado exitosamente: {file_path} (Latin-1)")

        elif ext == '.csv':
            sep = detectar_sep(file_path)
            try:
                df = pd.read_csv(file_path, sep=sep, engine='python', encoding='utf-8')
                logger.info(f"Archivo CSV cargado exitosamente: {file_path} (UTF-8)")
            except UnicodeDecodeError:
                df = pd.read_csv(file_path, sep=sep, engine='python', encoding='latin-1')
                logger.info(f"Archivo CSV cargado exitosamente: {file_path} (Latin-1)")
        else:
            logger.error(f"Formato no soportado: {ext}")
            raise ValueError(f"Formato no soportado: {ext}")
            
    except Exception as e:
        logger.error(f"Error crítico al cargar {file_path}: {e}")
        return None

    return df

def limpieza(df: pd.DataFrame) -> pd.DataFrame:
    """
    Realiza la limpieza de datos convirtiendo columnas específicas a 'Int16' y elimina duplicados.
    """
    if df is None:
        return None
        
    try:
        # Se asegura que las columnas existan antes de convertirlas para evitar errores si cambia el orden
        # Basado en la lógica original (índices 2 a 12 y 22 a 23)
        # Lo ideal a futuro es hacerlo por nombre de columnas.
        indices_to_convert = list(range(2, 13)) + list(range(22, 24))
        # Verificamos que el df tenga suficientes columnas
        if len(df.columns) > 23:
            columns_int8 = df.columns[indices_to_convert]
            df[columns_int8] = df[columns_int8].astype('Int16')
        else:
            logger.warning("El dataset no tiene las columnas esperadas en las posiciones indicadas.")
            
        df = df.drop_duplicates()
        logger.info(f"Limpieza de datos completada")
        return df
    except Exception as e:
        logger.error(f"Error al limpiar los datos: {e}")
        return None

def validacion_estructural(df, file_path):
    """
    Valida la integridad estructural comparando las filas del DataFrame vs el CSV.
    """
    if df is None:
        return False
        
    suma = sum(1 for line in open(file_path, encoding='utf-8', errors='ignore'))
    print(f"Líneas en CSV (con encabezado): {suma}\nFilas en DataFrame: {len(df)}")
    
    if suma - 1 == len(df):
        logger.info(f"Validacion estructural completada")
        return True
    else:
        logger.error(f"Validacion estructural fallida")
        return False

def generar_reporte(df, output_file):
    """
    Agrupa datos, calcula tasas y genera el Excel con gráfico.
    """
    if df is None:
        return
        
    try:
        # Agrupamos sumando sólo columnas numéricas
        df_temp = df.groupby(["Date"]).sum(numeric_only=True)
        
        # Validamos que existan las columnas necesarias para no romper el script
        required_cols = ["APR_HOM_TO", "REP_HOM_TO", "APR_MUJ_TO", "REP_MUJ_TO"]
        if not all(col in df_temp.columns for col in required_cols):
            logger.error("Faltan columnas requeridas para el reporte (APR/REP HOM/MUJ)")
            return

        df_totales_hombre = df_temp.loc[:, ["APR_HOM_TO", "REP_HOM_TO"]].sum(axis=1)
        df_totales_mujer = df_temp.loc[:, ["APR_MUJ_TO", "REP_MUJ_TO"]].sum(axis=1)
        
        df_crecimiento = df_temp[['APR_HOM_TO']].div(df_totales_hombre, axis=0).rename(columns={'APR_HOM_TO': 'Tasa de aprobacion Hombre'})
        df_crecimiento['Tasa de aprobacion Mujeres'] = df_temp[['APR_MUJ_TO']].div(df_totales_mujer, axis=0)
        df_crecimiento = df_crecimiento.reset_index()
    except Exception as e:
        logger.error(f"Error en el cálculo de tasa de aprobacion: {e}")
        return

    # Generación de Excel
    try:
        # Nos aseguramos que la carpeta destino exista
        os.makedirs(os.path.dirname(output_file), exist_ok=True)
        
        with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
            df_crecimiento.to_excel(writer, sheet_name="Reporte", index=False)
            workbook = writer.book
            worksheet = writer.sheets["Reporte"]

            min_col = worksheet.min_column
            max_col = worksheet.max_column
            min_fila = worksheet.min_row
            max_fila = worksheet.max_row

            bar = BarChart()

            data = Reference(worksheet, min_col=min_col + 1, max_col=max_col, min_row=min_fila, max_row=max_fila)
            categoria = Reference(worksheet, min_col=min_col, max_col=min_col, min_row=min_fila + 1, max_row=max_fila)

            bar.add_data(data, titles_from_data=True)
            bar.set_categories(categoria)

            worksheet.add_chart(bar, f"F{min_fila}")
            bar.style = 5
            bar.x_axis.title = "Fecha"
            bar.y_axis.title = "Tasa de aprobacion"
            bar.title = "Tasa de aprobacion por año"
            
        logger.info(f"Reporte generado exitosamente en {output_file}")
    except Exception as e:
        logger.error(f"Error al generar el reporte en Excel: {e}")
