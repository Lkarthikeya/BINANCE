def validate_order(symbol, side, order_type, quantity, price, stop_price):
    if not symbol:
        raise ValueError("Symbol is required")

    if side not in ("BUY", "SELL"):
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ("MARKET", "LIMIT", "STOP"):
        raise ValueError("Type must be MARKET, LIMIT, or STOP")

    if quantity <= 0:
        raise ValueError("Quantity must be > 0")

    if order_type == "LIMIT":
        if not price or price <= 0:
            raise ValueError("LIMIT order requires valid price")

    if order_type == "STOP":
        if not price or price <= 0:
            raise ValueError("STOP order requires limit price (--price)")
        if not stop_price or stop_price <= 0:
            raise ValueError("STOP order requires trigger price (--stop_price)")