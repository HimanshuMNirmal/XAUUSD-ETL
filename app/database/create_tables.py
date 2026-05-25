from sqlalchemy import text
from app.database.db_connection import engine

def create_tables():

    with engine.connect() as conn:

        conn.execute(
            text("""
                CREATE TABLE IF NOT EXISTS gold_prices (
                    id SERIAL PRIMARY KEY,
                    timestamp TIMESTAMP UNIQUE NOT NULL,
                    open_price FLOAT NOT NULL,
                    high_price FLOAT NOT NULL,
                    low_price FLOAT NOT NULL,
                    close_price FLOAT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
        )

        conn.execute(
            text("""
                CREATE TABLE IF NOT EXISTS gold_metrics (
                    id SERIAL PRIMARY KEY,
                    timestamp TIMESTAMP UNIQUE NOT NULL,
                    close_price FLOAT NOT NULL,
                    spread FLOAT NOT NULL,
                    candle_body FLOAT NOT NULL,
                    candle_direction VARCHAR(20) NOT NULL,
                    range_size FLOAT,
                    volatility_percent FLOAT,
                    upper_wick FLOAT,
                    lower_wick FLOAT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
        )

        conn.commit()