import argparse
import time
from src.utils import get_client
from src.logger import log

client = get_client()

def place_oco(symbol, side, quantity, take_profit_price, stop_price, stop_limit_price):
    """
    Simulates an OCO (One Cancels the Other) order in Binance Futures.
    :param symbol: Trading pair (e.g., "BTCUSDT")
    :param side: "BUY" or "SELL"
    :param quantity: Order size
    :param take_profit_price: Price for take-profit order
    :param stop_price: Trigger price for stop-loss
    :param stop_limit_price: Actual stop-limit order price
    """
    try:
        # 1. Place TAKE-PROFIT Limit Order
        tp_order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            timeInForce="GTC",
            quantity=quantity,
            price=take_profit_price
        )
        log(f"Take-Profit Order Placed: {tp_order}")

        # 2. Place STOP-LIMIT Order
        sl_order = client.futures_create_order(
            symbol=symbol,
            side="SELL" if side == "BUY" else "BUY",  # opposite direction
            type="STOP",
            timeInForce="GTC",
            quantity=quantity,
            stopPrice=stop_price,
            price=stop_limit_price
        )
        log(f"Stop-Loss Order Placed: {sl_order}")

        print("✅ OCO Orders Placed (TP + SL). Monitoring...")

        # 3. Monitor until one order executes
        tp_order_id = tp_order["orderId"]
        sl_order_id = sl_order["orderId"]

        while True:
            time.sleep(3)  # check every 3 seconds
            tp_status = client.futures_get_order(symbol=symbol, orderId=tp_order_id)
            sl_status = client.futures_get_order(symbol=symbol, orderId=sl_order_id)

            if tp_status["status"] == "FILLED":
                print("🎯 Take-Profit Filled! Cancelling Stop-Loss...")
                client.futures_cancel_order(symbol=symbol, orderId=sl_order_id)
                log("OCO Trigger: TP filled, SL cancelled.")
                break

            if sl_status["status"] == "FILLED":
                print("🛑 Stop-Loss Filled! Cancelling Take-Profit...")
                client.futures_cancel_order(symbol=symbol, orderId=tp_order_id)
                log("OCO Trigger: SL filled, TP cancelled.")
                break

    except Exception as e:
        log(f"OCO Order Failed: {e}")
        print("❌ Error placing OCO order:", e)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("symbol", help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("side", choices=["BUY", "SELL"], help="Main position direction")
    parser.add_argument("quantity", type=float, help="Order size")
    parser.add_argument("take_profit_price", type=float, help="Target TP price")
    parser.add_argument("stop_price", type=float, help="Trigger for SL")
    parser.add_argument("stop_limit_price", type=float, help="Actual SL limit price")
    args = parser.parse_args()

    place_oco(
        args.symbol,
        args.side,
        args.quantity,
        args.take_profit_price,
        args.stop_price,
        args.stop_limit_price,
    )
