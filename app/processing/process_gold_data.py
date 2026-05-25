from sqlalchemy import text
from app.database.db_connection import engine
from app.logging.logging import log_info
from app.database.insert_gold_metrics import insert_gold_metrics

def process_gold_data(candle_rows):
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT timestamp FROM gold_metrics")
        )
        processed_timestamps = {
            row[0] for row in result.fetchall()
        }
    
    new_metrics = []

    for row in candle_rows:

        if row["timestamp"] in processed_timestamps:
            continue

        spread = row["high_price"] - row["low_price"]
        candle_body = abs(
            row["close_price"] - row["open_price"]
        )
        if row["close_price"] > row["open_price"]:
            candle_direction = "bullish"
        else:
            candle_direction = "bearish"
        high_price = row["high_price"]
        low_price = row["low_price"]
        close_price = row["close_price"]
        open_price = row["open_price"]
        range_size = high_price - low_price
        volatility_percent = (
            (high_price - low_price) / close_price 
        ) * 100
        upper_wick = high_price - max(open_price, close_price)
        lower_wick = min(open_price, close_price) - low_price
        new_metrics.append({
            "timestamp": row["timestamp"],
            "close_price": close_price,
            "spread": spread,
            "candle_body": candle_body,
            "candle_direction": candle_direction,
            "range_size": range_size,
            "volatility_percent": volatility_percent,
            "upper_wick": upper_wick,
            "lower_wick": lower_wick
        })

    if len(new_metrics) == 0:
        log_info("No new metrics to insert")
        return
    
    insert_gold_metrics(new_metrics)

    log_info(f"Inserted {len(new_metrics)} rows into gold_metrics table")