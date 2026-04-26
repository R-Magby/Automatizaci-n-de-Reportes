import logging

class OnlyInfoFilter(logging.Filter):
    """
    Filtro para registrar únicamente mensajes con nivel INFO en el logger.
    """
    def filter(self, record):
        return record.levelno == logging.INFO

def setup_logger():
    """
    Configura y retorna el logger con tres manejadores diferentes.
    """
    logger = logging.getLogger("AutomatizacionReportes")
    logger.setLevel(logging.INFO)
    formatter = logging.Formatter("%(name)s  - %(asctime)s - %(levelname)s - %(message)s")
    
    if not logger.handlers:
        # logging info
        handler = logging.FileHandler("info.log", mode="a")
        handler.setLevel(logging.INFO)
        handler.setFormatter(formatter)
        handler.addFilter(OnlyInfoFilter())
        logger.addHandler(handler)
        
        # logging error
        handler_error = logging.FileHandler("error.log", mode="a")
        handler_error.setLevel(logging.ERROR)
        handler_error.setFormatter(formatter)
        logger.addHandler(handler_error)
        
        # logging critical
        handler_critical = logging.FileHandler("critical.log", mode="a")
        handler_critical.setLevel(logging.CRITICAL)
        handler_critical.setFormatter(formatter)
        logger.addHandler(handler_critical)
        
    return logger

logger = setup_logger()
