# Tanay Binance Futures Trading Bot

## 📌 Overview
This is a **CLI-based Binance Futures Trading Bot** that supports multiple order types:

- ✅ Market Orders  
- ✅ Limit Orders  
- ✅ Stop-Limit Orders  
- ✅ OCO (Take-Profit + Stop-Loss)  
- ✅ TWAP (Time-Weighted Average Price)  
- ✅ Grid Trading Strategy  

The bot also includes:  
- Input validation (symbols, prices, quantities)  
- Structured logging (`bot.log`)  
- Modular source code with clear file structure  

---

## 📂 Project Structure
Tanay_binance_bot/
│
├── src/
│ ├── utils.py # Binance client
│ ├── logger.py # Logging setup
│ ├── validator.py # Input validation
│ ├── market_orders.py # Market order logic
│ ├── limit_orders.py # Limit order logic
│ ├── advanced/
│ │ ├── stop_limit.py # Stop-limit order logic
│ │ ├── oco.py # OCO order simulation
│ │ ├── twap.py # TWAP strategy
│ │ └── grid_strategy.py # Grid strategy
│
├── bot.py # Unified CLI entry point
├── bot.log # Logs (auto-generated)
├── README.md # Setup, usage, instructions
├── report.pdf # Screenshots + explanations
└── requirements.txt


---

## ⚙️ Setup

1. Clone the repo:
   ```bash
   git clone https://github.com/<your_username>/Tanay_binance_bot.git
   cd Tanay_binance_bot

2. Create and activate a virtual environment:
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows

3. Install dependencies:
pip install -r requirements.txt

4. Add your Binance API keys in config.py:
API_KEY = "your_api_key"
API_SECRET = "your_api_secret"

🚀 Usage

Run from command line with:

python bot.py <order_type> <symbol> <side> <quantity> [options]

Examples:
Market Order
python bot.py market BTCUSDT BUY 0.01

Limit Order
python bot.py limit BTCUSDT BUY 0.01 --price 55000

Stop-Limit Order
python bot.py stop-limit BTCUSDT BUY 0.01 --stop_price 56500 --price 56600

OCO Order (TP + SL)
python bot.py oco BTCUSDT BUY 0.01 --take_profit_price 57000 --stop_price 55500 --stop_limit_price 55400

TWAP Order
python bot.py twap BTCUSDT BUY 0.05 --parts 5 --interval 10

Grid Strategy
python bot.py grid BTCUSDT BUY 0.001 --lower_price 55000 --upper_price 57000 --grids 10

