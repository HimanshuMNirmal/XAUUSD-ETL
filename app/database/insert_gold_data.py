from app.database.db_connection import engine
from sqlalchemy import text

def insert_gold_data(candle_data):

    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT timestamp FROM gold_prices")
        )
        existing_timestamps = {
            str(row[0]) for row in result.fetchall()
        }

        new_candles = []
        for candle in candle_data:

            if candle["timestamp"] not in existing_timestamps:
                new_candles.append(candle)

        if len(new_candles) > 0:

            conn.execute(
                text("""
                    INSERT INTO gold_prices
                    (
                        timestamp,
                        open_price,
                        high_price,
                        low_price,
                        close_price
                    )
                    VALUES
                    (
                        :timestamp,
                        :open_price,
                        :high_price,
                        :low_price,
                        :close_price
                    )
                """),
                new_candles
            )

            conn.commit()
        return new_candles