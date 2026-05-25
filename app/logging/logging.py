import logging

logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
def log_error(error):
    logging.error(error)

def log_info(info):
    logging.info(info)