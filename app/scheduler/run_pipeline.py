import time
import traceback
from app.ingestion.fetch_gold_data import fetch_gold_data
from app.processing.process_gold_data import process_gold_data
from app.logging.logging import log_error

def run_pipeline():
    while True:
        try:
            result = fetch_gold_data()
            process_gold_data(result)
            time.sleep(300)  
        except Exception as error:
            log_error('Pipeline Error: %s' % error)
            traceback.print_exc()