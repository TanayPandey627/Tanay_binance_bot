import argparse
import time
from src.utils import get_client
from src.logger import log

client = get_client()

def place_twap_order(symbol, side, total_quantity, parts, interval_sec):
    """
    Places a TWAP order (splits large order into smaller chunks over time).
    :param symbol: Trading pair (e.g., "BTCUSDT")
    :param side: "BUY" or "SELL"
    :param total_quantity: Total quantity to trade
    :param parts: Number of smaller orders
    :param interval_sec: Time gap (seconds) between orders
    """
    qty_per_order = round(total_quantity / parts, 6)  # divide into parts

    print(f"🚀 Starting TWAP: {parts} orders of {qty_per_order} {symbol} every {interval_sec}s")
    log(f"TWAP Start: {parts} x {qty_per_order} {side} {symbol}")

    for i in range(parts):
        try:
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=qty_per_order
            )
            log(f"TWAP Order {i+1}/{parts} Placed: {order}")
            print(f"✅ Order {i+1}/{parts} placed successfully")
        except Exception as e:
            log(f"TWAP Order {i+1} Failed: {e}")
            print(f"❌ Error in order {i+1}: {e}")

        if i < parts - 1:  # don’t wait after last order
            time.sleep(interval_sec)

    print("🎯 TWAP Completed Successfully!")
    log("TWAP Completed")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("symbol", help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("side", choices=["BUY", "SELL"])
    parser.add_argument("total_quantity", type=float, help="Total quantity to trade")
    parser.add_argument("parts", type=int, help="How many smaller orders to split into")
    parser.add_argument("interval_sec", type=int, help="Time gap (in seconds) between orders")
    args = parser.parse_args()

    place_twap_order(
        args.symbol,
        args.side,
        args.total_quantity,
        args.parts,
        args.interval_sec
    )
