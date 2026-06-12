import hmac
import hashlib
import time
import requests
from urllib.parse import urlencode
from bot.logging_config import setup_logger

logger = setup_logger()

BASE_URL = "https://testnet.binancefuture.com"

class BinanceClient:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _sign(self, params):
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()
        params["signature"] = signature
        return params

    def _get_timestamp(self):
        return int(time.time() * 1000)

    def place_order(self, symbol, side, order_type, quantity, price=None):
        endpoint = "/fapi/v1/order"
        url = BASE_URL + endpoint

        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
            "timestamp": self._get_timestamp()
        }

        if order_type.upper() == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        params = self._sign(params)

        logger.debug(f"Sending order request: {params}")

        try:
            response = self.session.post(url, params=params)
            data = response.json()

            if response.status_code == 200:
                logger.info(f"Order placed successfully: {data}")
            else:
                logger.error(f"API error: {data}")

            return response.status_code, data

        except requests.exceptions.ConnectionError:
            logger.error("Network error: Could not connect to Binance testnet")
            raise
        except requests.exceptions.Timeout:
            logger.error("Network error: Request timed out")
            raise
        except Exception as e:
            logger.error(f"Unexpected error: {str(e)}")
            raise
        