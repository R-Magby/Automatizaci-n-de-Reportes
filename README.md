# Automatización de Reporte de Rendimiento Escolar

Este proyecto consiste en un pipeline ETL automatizado construido en Python puro, Pandas y OpenPyxl, diseñado para extraer datos crudos, realizar limpieza de datos (gestión de tipos y eliminación de duplicados), validar la estructura de los archivos, y generar un reporte gerencial en Excel con gráficos incorporados de forma automática.

## Estructura del Proyecto

```text
proyecto-automatizacion/
├── data/
│   ├── raw/                  # Datos recortados
|   └── processed/            # Reportes generados (Reporte_.xlsx)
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

* **Logging Avanzado**: Implemente un registro de eventos (`logging`) categorizado en niveles (INFO, ERROR, CRITICAL). Los eventos quedan respaldados en archivos de texto para auditoría.
* **Modularización**: El código está dividido funcionalmente (`config.py`, `logger.py`, `etl.py`, `main.py`), permitiendo escabilidad y fácil mantenimiento.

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
