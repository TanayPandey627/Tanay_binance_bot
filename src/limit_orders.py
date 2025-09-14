import argparse
from src.utils import get_client
from src.logger import log

client = get_client()

def place_limit_order(symbol, side, quantity, price):
    """
    Places a limit order on Binance Futures
    :param symbol: Trading pair (e.g., "BTCUSDT")
    :param side: "BUY" or "SELL"
    :param quantity: Order quantity
    :param price: Target price for the order
    """
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",   # Good Till Cancelled
            quantity=quantity,
            price=price
        )
        log(f"Limit Order Placed: {order}")
        print("✅ Limit Order Successful:", order)
        return order
    except Exception as e:
        log(f"Limit Order Failed: {e}")
        print("❌ Error placing limit order:", e)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("symbol", help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("side", choices=["BUY", "SELL"], help="Order side")
    parser.add_argument("quantity", type=float, help="Quantity to trade")
    parser.add_argument("price", type=float, help="Limit price")
    args = parser.parse_args()

    place_limit_order(args.symbol, args.side, args.quantity, args.price)
