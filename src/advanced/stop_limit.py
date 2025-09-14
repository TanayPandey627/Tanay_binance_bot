import argparse
from src.utils import get_client
from src.logger import log

client = get_client()

def place_stop_limit_order(symbol, side, quantity, stop_price, limit_price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="STOP",
            timeInForce="GTC",
            quantity=quantity,
            stopPrice=stop_price,
            price=limit_price
        )
        log(f"Stop-Limit Order Placed: {order}")
        print("✅ Stop-Limit Order Successful:", order)
        return order
    except Exception as e:
        log(f"Stop-Limit Order Failed: {e}")
        print("❌ Error placing stop-limit order:", e)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("symbol")
    parser.add_argument("side", choices=["BUY", "SELL"])
    parser.add_argument("quantity", type=float)
    parser.add_argument("stop_price", type=float)
    parser.add_argument("limit_price", type=float)
    args = parser.parse_args()

    place_stop_limit_order(args.symbol, args.side, args.quantity, args.stop_price, args.limit_price)
