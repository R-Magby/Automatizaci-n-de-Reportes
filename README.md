# Automatización de Reporte de Rendimiento Escolar

Este proyecto consiste en un pipeline ETL automatizado construido en Python puro, Pandas y OpenPyxl, diseñado para extraer datos crudos, realizar limpieza de datos (gestión de tipos y eliminación de duplicados), validar la estructura de los archivos, y generar un reporte gerencial en Excel con gráficos incorporados de forma automática.

## Estructura del Proyecto

```text
proyecto-automatizacion/
├── data/
│   ├── raw/                  # Datos originales (ej. Numeric_recortado.csv)
│   └── processed/            # Reportes generados (ej. Reporte_.xlsx)
├── src/                      # Código fuente modularizado
│   ├── __init__.py
│   ├── config.py             # Rutas y configuración de entorno
│   ├── logger.py             # Configuración avanzada de logging
│   ├── etl.py                # Funciones de extracción, transformación y validación
│   └── main.py               # Orquestador del pipeline
├── trim_data.py              # Script utilitario para extraer una muestra de datos pesados
├── requirements.txt          # Dependencias
└── README.md
```

## Características Técnicas (Prácticas Profesionales)

* **Logging Avanzado**: El proyecto no utiliza simples `print()`, sino que implementa un registro de eventos (`logging`) categorizado en niveles (INFO, ERROR, CRITICAL). Los eventos quedan respaldados en archivos de texto para auditoría.
* **Manejo de Excepciones**: Uso robusto de bloques `try/except` que evitan la caída abrupta del pipeline ante inconsistencias de codificación (`UTF-8` vs `Latin-1`) o pérdida de columnas.
* **Modularización**: El código está dividido funcionalmente (`config.py`, `logger.py`, `etl.py`, `main.py`), permitiendo escabilidad y fácil mantenimiento.
* **Agnóstico a rutas relativas (Pathlib)**: Se usa `pathlib` para que el script pueda ser invocado desde cualquier directorio sin romperse por problemas de rutas mal formadas.

## Requisitos e Instalación

1. Es recomendable usar un entorno virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate # (En Windows: venv\Scripts\activate)
   ```
2. Instalar las dependencias:
   ```bash
   pip install -r requirements.txt
   ```

## Ejecución

1. Asegúrate de tener los datos en `data/raw/`. Puedes usar el script `trim_data.py` si quieres generar una muestra rápida de 500 filas de tu dataset original:
   ```bash
   python trim_data.py
   ```
2. Ejecuta el orquestador principal:
   ```bash
   python src/main.py
   ```
3. El archivo resultante estará en `data/processed/Reporte_.xlsx` y los logs se guardarán en la raíz del proyecto.
