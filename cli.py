import argparse
import os
from dotenv import load_dotenv
from bot.client import BinanceClient
from bot.validators import validate_inputs
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger()

def print_order_summary(symbol, side, order_type, quantity, price):
    print("\n--- Order Request Summary ---")
    print(f"  Symbol     : {symbol.upper()}")
    print(f"  Side       : {side.upper()}")
    print(f"  Order Type : {order_type.upper()}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    print("-----------------------------\n")

def print_order_response(data):
    print("\n--- Order Response ---")
    print(f"  Order ID     : {data.get('orderId', 'N/A')}")
    print(f"  Status       : {data.get('status', 'N/A')}")
    print(f"  Executed Qty : {data.get('executedQty', 'N/A')}")
    print(f"  Avg Price    : {data.get('avgPrice', 'N/A')}")
    print("----------------------\n")

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", required=True, help="Trading pair e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", dest="order_type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, help="Order quantity e.g. 0.01")
    parser.add_argument("--price", required=False, help="Price (required for LIMIT orders)")

    args = parser.parse_args()

    # Validate inputs
    errors = validate_inputs(args.symbol, args.side, args.order_type, args.quantity, args.price)
    if errors:
        print("\n❌ Validation Errors:")
        for error in errors:
            print(f"  - {error}")
        logger.error(f"Validation failed: {errors}")
        return

    # Load API credentials
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    if not api_key or not api_secret:
        print("❌ API_KEY and API_SECRET not found in .env file")
        logger.error("Missing API credentials")
        return

    # Print summary
    print_order_summary(args.symbol, args.side, args.order_type, args.quantity, args.price)

    # Place order
    try:
        client = BinanceClient(api_key, api_secret)

        if args.order_type.upper() == "MARKET":
            status_code, response = place_market_order(
                client, args.symbol, args.side, args.quantity
            )
        else:
            status_code, response = place_limit_order(
                client, args.symbol, args.side, args.quantity, args.price
            )

        if status_code == 200:
            print("✅ Order placed successfully!")
            print_order_response(response)
            logger.info("Order completed successfully")
        else:
            print(f"❌ Order failed: {response.get('msg', 'Unknown error')}")
            logger.error(f"Order failed with status {status_code}: {response}")

    except Exception as e:
        print(f"❌ Error: {str(e)}")
        logger.error(f"Exception during order placement: {str(e)}")

if __name__ == "__main__":
    main()