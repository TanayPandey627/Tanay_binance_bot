import argparse
from src.utils import get_client
from src.logger import log

client = get_client()

def place_market_order(symbol, side, quantity):
    """
    Places a market order on Binance Futures
    :param symbol: Trading pair (e.g., "BTCUSDT")
    :param side: "BUY" or "SELL"
    :param quantity: Order quantity (in contracts)
    """
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )
        log(f"Market Order Placed: {order}")
        print("✅ Market Order Successful:", order)
        return order
    except Exception as e:
        log(f"Market Order Failed: {e}")
        print("❌ Error placing market order:", e)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("symbol", help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("side", choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("quantity", type=float, help="Quantity to trade")
    args = parser.parse_args()

    place_market_order(args.symbol, args.side, args.quantity)
