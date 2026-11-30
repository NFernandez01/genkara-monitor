
import logging
import os

from logging.handlers import RotatingFileHandler
from config import ENVIRONMENT


LOG_LEVEL = (
    logging.DEBUG
    if ENVIRONMENT == "development"
    else logging.INFO
)

LOG_FORMAT = (
    "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)

DATE_FORMAT = "%Y-%m-%d %H:%M:%S"

# Creamos la carpeta de logs si no existe
os.makedirs("logs", exist_ok=True)

# Configuramos el formato
formatter = logging.Formatter(
    LOG_FORMAT,
    datefmt=DATE_FORMAT
)

# Handler para consola
console_handler = logging.StreamHandler()
console_handler.setLevel(LOG_LEVEL)
console_handler.setFormatter(formatter)

# Handler para archivo con rotación automática
file_handler = RotatingFileHandler(
    filename="logs/monitor.log",
    maxBytes=1_000_000,
    backupCount=3,
    encoding="utf-8"
)

file_handler.setLevel(LOG_LEVEL)
file_handler.setFormatter(formatter)


def get_logger(name):

    logger = logging.getLogger(name)

    logger.setLevel(LOG_LEVEL)

    # Evitamos agregar handlers repetidos
    if not logger.handlers:
        logger.addHandler(console_handler)
        logger.addHandler(file_handler)

    logger.propagate = False

    return logger
