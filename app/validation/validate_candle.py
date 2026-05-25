def validate_candle(candle):

    required_fields = [
        "timestamp",
        "open_price",
        "high_price",
        "low_price",
        "close_price"
    ]

    for field in required_fields:
        if field not in candle:
            return False

    try:
        open_price = float(candle["open_price"])
        high_price = float(candle["high_price"])
        low_price = float(candle["low_price"])
        close_price = float(candle["close_price"])

    except:
        return False

    # logical validation
    if high_price < low_price:
        return False

    if open_price <= 0 or close_price <= 0:
        return False

    return True