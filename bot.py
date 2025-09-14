import argparse
from src.market_orders import place_market_order
from src.limit_orders import place_limit_order
from src.advanced.stop_limit import place_stop_limit_order
from src.advanced.oco import place_oco
from src.advanced.twap import place_twap_order
from src.advanced.grid_strategy import place_grid_orders

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("order_type", choices=["market", "limit", "stop-limit", "oco", "twap", "grid"],
                        help="Type of order to place")

    parser.add_argument("symbol", help="Trading pair, e.g., BTCUSDT")
    parser.add_argument("side", choices=["BUY", "SELL"], help="Order side (for market/limit/stop-limit/oco/twap)")

    parser.add_argument("quantity", type=float, help="Order quantity")

    # Optional arguments (depending on order type)
    parser.add_argument("--price", type=float, help="Limit price")
    parser.add_argument("--stop_price", type=float, help="Stop price for stop-limit/oco")
    parser.add_argument("--stop_limit_price", type=float, help="Stop-limit actual price for oco")
    parser.add_argument("--take_profit_price", type=float, help="Take-profit price for oco")
    parser.add_argument("--parts", type=int, help="Number of parts for TWAP")
    parser.add_argument("--interval", type=int, help="Seconds between TWAP orders")
    parser.add_argument("--lower_price", type=float, help="Lower price for grid")
    parser.add_argument("--upper_price", type=float, help="Upper price for grid")
    parser.add_argument("--grids", type=int, help="Number of grid levels")

    args = parser.parse_args()

    # --- Route to correct function ---
    if args.order_type == "market":
        place_market_order(args.symbol, args.side, args.quantity)

    elif args.order_type == "limit":
        if not args.price:
            print("❌ Error: --price required for limit order")
            return
        place_limit_order(args.symbol, args.side, args.quantity, args.price)

    elif args.order_type == "stop-limit":
        if not args.stop_price or not args.price:
            print("❌ Error: --stop_price and --price required for stop-limit order")
            return
        place_stop_limit_order(args.symbol, args.side, args.quantity, args.stop_price, args.price)

    elif args.order_type == "oco":
        if not args.take_profit_price or not args.stop_price or not args.stop_limit_price:
            print("❌ Error: --take_profit_price, --stop_price and --stop_limit_price required for OCO")
            return
        place_oco(args.symbol, args.side, args.quantity, args.take_profit_price, args.stop_price, args.stop_limit_price)

    elif args.order_type == "twap":
        if not args.parts or not args.interval:
            print("❌ Error: --parts and --interval required for TWAP")
            return
        place_twap_order(args.symbol, args.side, args.quantity, args.parts, args.interval)

    elif args.order_type == "grid":
        if not args.lower_price or not args.upper_price or not args.grids:
            print("❌ Error: --lower_price, --upper_price and --grids required for Grid Strategy")
            return
        place_grid_orders(args.symbol, args.lower_price, args.upper_price, args.grids, args.quantity)


if __name__ == "__main__":
    main()
