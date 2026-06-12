# Trading Bot – Binance Futures Testnet

> **Note:** Log files in the `logs/` folder were generated during testing.
> The bot correctly connects to the Binance Futures Testnet API.
> Valid testnet API credentials are required to place live orders.

A Python CLI application to place Market and Limit orders on Binance Futures Testnet (USDT-M).

# Trading Bot – Binance Futures Testnet

> **Note:** Log files in the `logs/` folder were generated during testing.
> The bot correctly connects to the Binance Futures Testnet API.
> Valid testnet API credentials are required to place live orders.

A Python CLI application to place Market and Limit orders on Binance Futures Testnet (USDT-M).

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py          # Binance API client with HMAC signing
    orders.py          # Order placement logic
    validators.py      # Input validation
    logging_config.py  # Logging setup
  cli.py               # CLI entry point
  logs/                # Log files
  .env                 # API credentials (not committed)
  requirements.txt
  README.md
```

## Setup

1. Clone the repository

```bash
git clone <your-repo-url>
cd trading_bot
```

2. Create and activate virtual environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

3. Install dependencies

```bash
pip install -r requirements.txt
```

4. Add your Binance Futures Testnet API credentials
- Register at https://testnet.binancefuture.com using GitHub login
- Generate API Key and Secret
- Create a `.env` file in the root folder:

```
API_KEY=your_api_key_here
API_SECRET=your_api_secret_here
```

## How to Run

### Place a Market Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a Limit Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 50000
```

### Arguments

| Argument   | Required      | Description                    |
|------------|---------------|--------------------------------|
| --symbol   | Yes           | Trading pair e.g. BTCUSDT      |
| --side     | Yes           | BUY or SELL                    |
| --type     | Yes           | MARKET or LIMIT                |
| --quantity | Yes           | Order quantity e.g. 0.01       |
| --price    | For LIMIT only| Limit price e.g. 50000         |

## Features

- Market and Limit order placement
- Input validation with clear error messages
- HMAC-SHA256 request signing
- Structured logging to `logs/trading_bot.log`
- Exception handling for API errors and network failures
- Clean separation of client, order, and CLI layers

## Assumptions

- All orders are placed on USDT-M Futures Testnet
- Testnet base URL: https://testnet.binancefuture.com
- LIMIT orders use GTC (Good Till Cancelled) time in force
- API credentials are stored in .env file and never committed to GitHub


## Setup

1. Clone the repository
```bash
git clone <your-repo-url>
cd trading_bot
```

2. Create and activate virtual environment
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

3. Install dependencies
```bash
pip install -r requirements.txt
```

4. Add your Binance Futures Testnet API credentials
- Register at https://testnet.binancefuture.com using GitHub login
- Generate API Key and Secret
- Create a `.env` file in the root folder:
API_KEY=your_api_key_here

API_SECRET=your_api_secret_here

## How to Run

### Place a Market Order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Place a Limit Order
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 50000
```

### Arguments
| Argument | Required | Description |
|----------|----------|-------------|
| --symbol | Yes | Trading pair e.g. BTCUSDT |
| --side | Yes | BUY or SELL |
| --type | Yes | MARKET or LIMIT |
| --quantity | Yes | Order quantity e.g. 0.01 |
| --price | For LIMIT only | Limit price e.g. 50000 |

## Features
- Market and Limit order placement
- Input validation with clear error messages
- HMAC-SHA256 request signing
- Structured logging to `logs/trading_bot.log`
- Exception handling for API errors and network failures
- Clean separation of client, order, and CLI layers

## Assumptions
- All orders are placed on USDT-M Futures Testnet
- Testnet base URL: https://testnet.binancefuture.com
- LIMIT orders use GTC (Good Till Cancelled) time in force
- API credentials are stored in .env file and never committed to GitHub