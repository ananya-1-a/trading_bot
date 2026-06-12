from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger()

def place_market_order(client: BinanceClient, symbol, side, quantity):
    logger.info(f"Placing MARKET order | Symbol: {symbol} | Side: {side} | Quantity: {quantity}")
    status_code, response = client.place_order(
        symbol=symbol,
        side=side,
        order_type="MARKET",
        quantity=quantity
    )
    return status_code, response

def place_limit_order(client: BinanceClient, symbol, side, quantity, price):
    logger.info(f"Placing LIMIT order | Symbol: {symbol} | Side: {side} | Quantity: {quantity} | Price: {price}")
    status_code, response = client.place_order(
        symbol=symbol,
        side=side,
        order_type="LIMIT",
        quantity=quantity,
        price=price
    )
    return status_code, response