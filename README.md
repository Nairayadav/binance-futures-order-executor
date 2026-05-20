# Binance Futures Testnet Trading Bot

A Python-based command-line trading bot designed for Binance USDT-M Futures Testnet.

The application supports MARKET and LIMIT order placement with structured logging, validation, and exception handling. The project was built with a modular structure to keep the code clean, reusable, and easy to maintain.

---

# Features

- Place BUY and SELL orders
- Supports MARKET and LIMIT order types
- Command-line interface using argparse
- Input validation for order parameters
- Structured logging for requests, responses, and errors
- Local order history tracking
- Modular project structure

---

# Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   └── logging_config.py
│
├── logs/
│   ├── trading.log
│   └── order_history.txt
│
├── cli.py
├── .env
├── requirements.txt
└── README.md
```

---

# Technologies Used

- Python 3.x
- Binance Futures Testnet
- requests
- python-dotenv
- argparse
- logging

---

# Setup Instructions

## 1. Clone Repository

```bash
git clone <your_repository_link>
cd trading_bot
```

---

## 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 3. Configure Environment Variables

Create a `.env` file in the root directory.

Example:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_secret_key
```

---

# Running the Application

## MARKET Order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

## LIMIT Order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 120000
```

---

# Example Output

```text
========================================
ORDER REQUEST
========================================
Symbol      : BTCUSDT
Side        : BUY
Order Type  : MARKET
Quantity    : 0.001
========================================

========================================
ORDER EXECUTED SUCCESSFULLY
========================================
Order ID      : 5721948
Status        : FILLED
Executed Qty  : 0.001
Average Price : 108500.25
========================================
```

---

# Logging

The project stores logs inside the `logs/` directory.

## trading.log

Contains:
- API request logs
- API response logs
- error logs

## order_history.txt

Stores previously executed order responses.

---

# Validation and Error Handling

The application validates:
- order side
- order type
- quantity value
- missing LIMIT order price

Exception handling is implemented for:
- invalid user input
- API failures
- request/response issues

---

# Design Decisions

The project uses a modular structure to separate:
- API logic
- order execution logic
- validation
- logging
- command-line interface

This improves readability and makes the project easier to maintain and extend.

---

# Assumptions

- The bot supports Binance USDT-M Futures Testnet only
- MARKET and LIMIT orders are implemented
- Quantity precision depends on Binance symbol rules

---

# Notes

Due to Binance Testnet API verification restrictions in some regions, a mocked response fallback was added for testing and demonstration purposes.

---

# Future Improvements

- Stop-Limit order support
- Better CLI UX
- Live order status tracking
- Web dashboard integration

---

# Author

Naira Yadav
B.Tech CSE (Cyber Security)