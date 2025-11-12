import os
import logging

if not os.path.exists("logs"):
    os.makedirs("logs")


# Damos un nombre al logger
logger = logging.getLogger("Google Trends Logger")
logger.setLevel(logging.INFO)

# Se crea el formateador
formatter = logging.Formatter('%(asctime)s - %(name)s (%(filename)s:%(lineno)d) - %(levelname)s - %(message)s')

# Creamos los handlers
file_handler = logging.FileHandler('logs/test_google_trends.log', mode='a', encoding='utf-8')
file_handler.setFormatter(formatter)

console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# Si no tenemos handlers, los agregamos
if not logger.handlers:
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)