from sqlalchemy import text
from app.database.db_connection import engine

def insert_gold_metrics(candle_metrics_data):
    with engine.connect() as conn:
        result = conn.execute(
            text("""
                INSERT INTO gold_metrics (
                    timestamp,
                    close_price,
                    spread,
                    candle_body,
                    candle_direction,
                    range_size,
                    volatility_percent,
                    upper_wick,
                    lower_wick
                )
                VALUES (
                    :timestamp,
                    :close_price,
                    :spread,
                    :candle_body,
                    :candle_direction,
                    :range_size,
                    :volatility_percent,
                    :upper_wick,
                    :lower_wick
                )
                ON CONFLICT (timestamp)
                DO NOTHING
            """),candle_metrics_data)
        conn.commit()