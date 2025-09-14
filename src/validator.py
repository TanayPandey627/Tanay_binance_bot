from src.utils import get_client

client = get_client()

def validate_symbol(symbol: str) -> bool:
    """Check if the trading pair exists on Binance Futures."""
    try:
        exchange_info = client.futures_exchange_info()
        symbols = [s["symbol"] for s in exchange_info["symbols"]]
        if symbol not in symbols:
            raise ValueError(f"Invalid symbol: {symbol}. Try BTCUSDT, ETHUSDT, etc.")
        return True
    except Exception as e:
        raise ValueError(f"Error validating symbol: {e}")


def validate_quantity(quantity: float) -> bool:
    """Ensure quantity is positive."""
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")
    return True


def validate_price(price: float) -> bool:
    """Ensure price is positive."""
    if price <= 0:
        raise ValueError("Price must be greater than 0.")
    return True


def validate_limit_order(symbol: str, side: str, quantity: float, price: float) -> bool:
    """Ensure limit order makes sense compared to market price."""
    validate_symbol(symbol)
    validate_quantity(quantity)
    validate_price(price)

    ticker = client.futures_symbol_ticker(symbol=symbol)
    market_price = float(ticker["price"])

    if side.upper() == "BUY" and price >= market_price:
        raise ValueError(f"BUY Limit price ({price}) must be LOWER than market price ({market_price}).")
    elif side.upper() == "SELL" and price <= market_price:
        raise ValueError(f"SELL Limit price ({price}) must be HIGHER than market price ({market_price}).")

    return True


def validate_stop_limit(symbol: str, side: str, stop_price: float, limit_price: float):
    """Ensure stop-limit makes sense relative to market."""
    ticker = client.futures_symbol_ticker(symbol=symbol)
    market_price = float(ticker["price"])

    if side.upper() == "BUY":
        if stop_price <= market_price:
            raise ValueError(f"BUY Stop price ({stop_price}) must be ABOVE current price ({market_price}).")
        if limit_price < stop_price:
            raise ValueError(f"BUY Limit price ({limit_price}) must be >= Stop price ({stop_price}).")

    elif side.upper() == "SELL":
        if stop_price >= market_price:
            raise ValueError(f"SELL Stop price ({stop_price}) must be BELOW current price ({market_price}).")
        if limit_price > stop_price:
            raise ValueError(f"SELL Limit price ({limit_price}) must be <= Stop price ({stop_price}).")

    return True
