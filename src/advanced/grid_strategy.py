import argparse
import time
from src.utils import get_client
from src.logger import log

client = get_client()

def place_grid_orders(symbol, lower_price, upper_price, grids, quantity):
    """
    Places a grid of BUY/SELL limit orders between lower and upper price.
    :param symbol: Trading pair (e.g., "BTCUSDT")
    :param lower_price: Minimum price of grid
    :param upper_price: Maximum price of grid
    :param grids: Number of grid levels
    :param quantity: Quantity per order
    """
    price_step = (upper_price - lower_price) / grids
    buy_orders = []
    sell_orders = []

    print(f"🚀 Starting Grid Strategy: {grids} levels between {lower_price} and {upper_price}")
    log(f"Grid Strategy Start: {symbol} {lower_price}-{upper_price} with {grids} grids")

    for i in range(grids + 1):
        price = round(lower_price + i * price_step, 2)

        if price < (lower_price + upper_price) / 2:
            # Place BUY order in lower half of range
            try:
                order = client.futures_create_order(
                    symbol=symbol,
                    side="BUY",
                    type="LIMIT",
                    timeInForce="GTC",
                    quantity=quantity,
                    price=price
                )
                buy_orders.append(order)
                log(f"Grid BUY Order Placed at {price}: {order}")
                print(f"✅ BUY Order at {price}")
            except Exception as e:
                log(f"Grid BUY Failed at {price}: {e}")
                print(f"❌ Error placing BUY at {price}: {e}")

        else:
            # Place SELL order in upper half of range
            try:
                order = client.futures_create_order(
                    symbol=symbol,
                    side="SELL",
                    type="LIMIT",
                    timeInForce="GTC",
                    quantity=quantity,
                    price=price
                )
                sell_orders.append(order)
                log(f"Grid SELL Order Placed at {price}: {order}")
                print(f"✅ SELL Order at {price}")
            except Exception as e:
                log(f"Grid SELL Failed at {price}: {e}")
                print(f"❌ Error placing SELL at {price}: {e}")

        time.sleep(0.5)  # small pause to avoid API spam

    print("🎯 Grid Strategy Setup Complete")
    log("Grid Strategy Setup Complete")

    return buy_orders, sell_orders


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("symbol", help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("lower_price", type=float, help="Lower grid price")
    parser.add_argument("upper_price", type=float, help="Upper grid price")
    parser.add_argument("grids", type=int, help="Number of grid levels")
    parser.add_argument("quantity", type=float, help="Quantity per order")
    args = parser.parse_args()

    place_grid_orders(
        args.symbol,
        args.lower_price,
        args.upper_price,
        args.grids,
        args.quantity
    )
