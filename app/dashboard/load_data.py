import pandas as pd
from sqlalchemy import text
from app.database.db_connection import engine
from app.analytics.calculate_indicators import add_moving_averages, add_volatility_average, add_price_change

def load_gold_metrics():

    query = text("""
        SELECT *
        FROM gold_metrics
        ORDER By timestamp DESC
    """)

    with engine.connect() as conn:
        df = pd.read_sql(query, conn)
    
    df = add_moving_averages(df)
    df = add_volatility_average(df)
    df = add_price_change(df)
    
    return df


def load_gold_prices():

    query = text("""
        SELECT *
        FROM gold_prices
        ORDER By timestamp DESC
    """)

    with engine.connect() as conn:
        df = pd.read_sql(query, conn)
    return df