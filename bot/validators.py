def validate_inputs(symbol, side, order_type, quantity, price):
    errors = []

    # Validate symbol
    if not symbol or not isinstance(symbol, str):
        errors.append("Symbol is required and must be a string (e.g. BTCUSDT)")
    else:
        symbol = symbol.upper()

    # Validate side
    if side.upper() not in ["BUY", "SELL"]:
        errors.append("Side must be BUY or SELL")

    # Validate order type
    if order_type.upper() not in ["MARKET", "LIMIT"]:
        errors.append("Order type must be MARKET or LIMIT")

    # Validate quantity
    try:
        quantity = float(quantity)
        if quantity <= 0:
            errors.append("Quantity must be a positive number")
    except (TypeError, ValueError):
        errors.append("Quantity must be a valid number")

    # Validate price for LIMIT orders
    if order_type.upper() == "LIMIT":
        if price is None:
            errors.append("Price is required for LIMIT orders")
        else:
            try:
                price = float(price)
                if price <= 0:
                    errors.append("Price must be a positive number")
            except (TypeError, ValueError):
                errors.append("Price must be a valid number")

    return errors