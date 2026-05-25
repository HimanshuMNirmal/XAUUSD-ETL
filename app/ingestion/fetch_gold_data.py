import requests
import json
import dotenv
from app.database.insert_gold_data import insert_gold_data
from app.logging.logging import log_error, log_info
from app.config.settings import API_KEY, API_URL
from app.validation.validate_candle import validate_candle

def fetch_gold_data(symbol="XAU/USD",interval="5min",outputsize=100):
    parameters = {
        "symbol": symbol,
        "interval": interval,
        "outputsize": outputsize,
        "apikey": API_KEY
    }

    response = requests.get(API_URL, params=parameters)

    if response.status_code == 200:
        data = response.json()

        if "values" not in data:
            log_error("Error: No values in response")
            log_error(response.text)
            exit(1)

        if len(data["values"]) == 0:
            log_error("Error: No values in response")
            log_error(response.text)
            exit(1)
            
        candle_data = []

        for candle in data["values"]:
            timestamp = candle["datetime"]
            open_price = float(candle["open"])
            high_price = float(candle["high"])
            low_price = float(candle["low"])
            close_price = float(candle["close"])
            
            candle = {
                "timestamp": timestamp,
                "open_price": open_price,
                "high_price": high_price,
                "low_price": low_price,
                "close_price": close_price
            }

            if not validate_candle(candle):
                log_error(f"Error: Invalid candle data for {timestamp}")
                continue
            
            candle_data.append(candle)
        
        inserted_rows = insert_gold_data(candle_data)
        
        log_info(f"Inserted {len(inserted_rows)} gold data records")
        
        return inserted_rows
    else:
        log_error(f"Error: {response.status_code}")
        log_error(response.text)
        exit(1)
