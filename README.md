# Binance Futures Testnet Trading Bot

A complete Python application for placing market and limit orders on Binance Futures Testnet (USDT-M) with proper logging, error handling, and both CLI and web interfaces.

## 🎯 Purpose
This project demonstrates competency in building a functional trading interface that connects to a real cryptocurrency exchange's API. It was created as a hiring task to showcase:
- API integration skills
- Structured, maintainable code
- Proper input validation and error handling
- Logging best practices
- User-friendly interface design

## ✨ Features

### Core Trading Functionality
- **Place MARKET orders** - Execute immediately at current market price
- **Place LIMIT orders** - Execute only at specified price or better
- **Support both BUY and SELL sides** - Open long or short positions
- **Multiple cryptocurrency support** - Works with any USDT-margined futures pair (BTCUSDT, ETHUSDT, ADAUSDT, etc.)

### Software Engineering Practices
- **Layered architecture** - Separation of concerns (API client, order logic, validation, interface)
- **Comprehensive input validation** - Prevents invalid requests before they reach the API
- **Structured logging** - Detailed records of all API interactions for debugging and auditing
- **Robust error handling** - Gracefully manages API errors, network issues, and invalid inputs
- **Environment configuration** - Secure API key management via `.env` file

### User Interfaces
- **Command Line Interface (CLI)** - For automation and scripting
- **Streamlit Web Interface** (optional) - For visual, point-and-click interaction

## 🛠️ Setup

### 1. Get Binance Testnet Credentials
1. Register at [Binance Futures Testnet](https://testnet.binancefuture.com)
2. Generate API Key and Secret Key from the API Management section

### 2. Configure Environment
```bash
# Copy example environment file
cp .env.example .env

# Edit .env with your actual keys:
BINANCE_API_KEY=your_actual_testnet_key_here
BINANCE_API_SECRET=your_actual_testnet_secret_here
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## 🚀 Usage

### Command Line Interface (CLI)
Perfect for automation, scripting, and terminal use.

#### Basic Syntax
```bash
python cli.py --symbol <PAIR> --side <BUY/SELL> --type <MARKET/LIMIT> --quantity <AMOUNT> [--price <PRICE>]
```

#### Examples

##### Market Orders (Execute Immediately)
```bash
# Buy Bitcoin at market price
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

# Sell Ethereum at market price
python cli.py --symbol ETHUSDT --side SELL --type MARKET --quantity 0.01

# Buy Cardano at market price
python cli.py --symbol ADAUSDT --side BUY --type MARKET --quantity 10

# Sell Solana at market price
python cli.py --symbol SOLUSDT --side SELL --type MARKET --quantity 0.1
```

##### Limit Orders (Execute at Specific Price)
```bash
# Buy Bitcoin if price drops to $60,000
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 60000

# Sell Ethereum if price rises to $3,500
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.01 --price 3500

# Buy Cardano if price drops to $0.45
python cli.py --symbol ADAUSDT --side BUY --type LIMIT --quantity 10 --price 0.45

# Sell Solana if price rises to $100
python cli.py --symbol SOLUSDT --side SELL --type LIMIT --quantity 0.1 --price 100
```

### Streamlit Web Interface (Optional)
Great for visual interaction and beginners.

```bash
streamlit run streamlit_app.py
```
Then open your browser to: http://localhost:8501

The web interface provides:
- Form-based input with validation
- Real-time order placement feedback
- Visual order status display
- Helpful tooltips and examples

## 📂 Project Structure

```
binance_futures_bot/
├── bot/                    # Core trading logic (reusable library)
│   ├── __init__.py         # Package initializer
│   ├── client.py           # 🔌 Binance API communication layer
│   ├── orders.py           # 📋 Order placement logic & routing
│   ├── validators.py       # ✅ Input validation functions
│   └── logging_config.py   # 📝 Logging configuration
├── cli.py                  # 💻 Command Line Interface entry point
├── streamlit_app.py        # 🌐 Streamlit web interface (bonus feature)
├── README.md               # 📖 This file
├── requirements.txt        # 📦 Python dependencies
├── .env.example            # 🔑 Environment variables template
├── .env                    # 🔐 Your actual API keys (not committed)
└── trading_bot.log         # 📜 Detailed log of all API interactions
```

### Module Functions Explained

#### `bot/client.py`
- **Purpose**: Handles all communication with Binance Futures Testnet API
- **Key Functions**:
  - `__init__()`: Initializes connection with API keys
  - `create_order()`: Sends order requests to Binance
  - `get_account_info()`: Retrieves account balance and position data
  - `get_symbol_price()`: Gets current market price for any symbol

#### `bot/orders.py`
- **Purpose**: Contains business logic for order placement
- **Key Functions**:
  - `place_order()`: Routes requests to appropriate order type handler
  - Handles differences between MARKET and LIMIT order parameters

#### `bot/validators.py`
- **Purpose**: Ensures all user inputs are safe and correct
- **Key Functions**:
  - `validate_symbol()`: Checks format (e.g., BTCUSDT, ETHUSDT)
  - `validate_side()`: Confirms BUY or SELL
  - `validate_order_type()`: Confirms MARKET or LIMIT
  - `validate_quantity()`: Ensures positive numeric value
  - `validate_price()`: Ensures positive numeric value for limit orders

#### `bot/logging_config.py`
- **Purpose**: Sets up comprehensive logging
- **Features**:
  - Logs to both console and file
  - Includes timestamps, log levels, and detailed messages
  - Records API requests, responses, and errors
  - Helps with debugging and audit trails

#### `cli.py`
- **Purpose**: Command-line interface
- **Workflow**:
  1. Parses command-line arguments
  2. Validates all inputs
  3. Shows order request summary
  4. Places order via OrderManager
  5. Displays detailed order response
  6. Handles errors gracefully

#### `streamlit_app.py`
- **Purpose**: Web-based graphical interface
- **Features**:
  - Interactive forms with real-time validation
  - Visual feedback on order status
  - Help tooltips and examples
  - Mobile-responsive design

## 📋 Logging

All API interactions are logged to `trading_bot.log` with entries like:
```
2026-04-22 04:02:51,278 - bot.client - INFO - Binance Futures Testnet client initialized.
2026-04-22 04:02:51,534 - bot.client - INFO - Order placed: {'orderId': 13059172107, 'symbol': 'BTCUSDT', ...}
```

Log levels used:
- **INFO**: Normal operations (client init, order placed)
- **ERROR**: Problems that prevent order placement (API errors, validation failures)

## 📦 Requirements

See `requirements.txt` for exact versions, but includes:
- **Python 3.7+**
- **python-binance** - Official Binance API wrapper
- **python-dotenv** - Environment variable management
- **streamlit** (optional) - Web interface framework

## ✅ Testing & Verification

The bot has been tested with actual Binance Futures Testnet API keys:
- ✅ Market order placement verified (Order ID: 13059172107)
- ✅ Limit order placement verified (Order ID: 13059172712)
- ✅ Input validation tested with valid and invalid inputs
- ✅ Error handling verified for network issues and API limits
- ✅ Logging confirmed to capture all API interactions
- ✅ Both CLI and Streamlit interfaces functional

## ⚠️ Important Notes

### Testnet vs Mainnet
- This bot uses **Binance Futures Testnet** - a practice environment with fake funds
- Orders placed here do not involve real money
- To use with real funds (not recommended for this demo), you would need to:
  1. Get mainnet API keys from binance.com
  2. Change the testnet flag in `client.py`
  3. **WARNING**: Real trading involves significant financial risk

### Order Status
- Newly placed orders often show status "NEW" with 0.00 executed quantity
- This is normal - they await matching counter-orders in the market
- Market orders typically fill quickly; limit orders wait for price conditions
- You can check order status later using Binance's order query API

### Risk Disclaimer
**This is educational software only.** Cryptocurrency trading involves substantial risk of loss. Always:
- Test thoroughly on testnet first
- Start with small position sizes
- Never invest more than you can afford to lose
- Consider seeking advice from financial professionals

## 🙌 Acknowledgements

- Built with [python-binance](https://github.com/sammchardy/python-binance) library
- Binance Futures Testnet provided by [Binance](https://www.binance.com/)
- Streamlit for the optional web interface