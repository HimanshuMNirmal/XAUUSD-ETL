def add_sma(df, period=10):

    df = df.sort_values(by="timestamp")

    df[f'sma_{period}'] = df['close_price'].rolling(window=period).mean()
    
    return df