def add_moving_averages(df):

    df["ma_5"] = (
        df["close_price"]
        .rolling(window=5)
        .mean()
    )

    df["ma_20"] = (
        df["close_price"]
        .rolling(window=20)
        .mean()
    )

    return df

def add_volatility_average(df):

    df["avg_volatility"] = (
        df["volatility_percent"]
        .rolling(window=10)
        .mean()
    )

    return df

def add_price_change(df):

    df["price_change_percent"] = (
        df["close_price"]
        .pct_change()
    ) * 100

    return df