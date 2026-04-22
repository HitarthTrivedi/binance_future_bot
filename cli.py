#!/usr/bin/env python3
"""
CLI entry point for the Binance Futures Testnet Trading Bot
"""
import argparse
import sys
from bot.orders import OrderManager
from bot.client import BinanceClient
from bot.validators import (
    validate_symbol, validate_side, validate_order_type,
    validate_quantity, validate_price
)
from bot.logging_config import setup_logger

logger = setup_logger(__name__)

def main():
    parser = argparse.ArgumentParser(
        description='Place orders on Binance Futures Testnet (USDT-M)',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  Place a market buy order:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

  Place a limit sell order:
    python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 60000
        '''
    )

    parser.add_argument(
        '--symbol',
        required=True,
        help='Trading symbol (e.g., BTCUSDT)'
    )

    parser.add_argument(
        '--side',
        required=True,
        choices=['BUY', 'SELL'],
        help='Order side (BUY or SELL)'
    )

    parser.add_argument(
        '--type',
        required=True,
        choices=['MARKET', 'LIMIT'],
        dest='order_type',
        help='Order type (MARKET or LIMIT)'
    )

    parser.add_argument(
        '--quantity',
        required=True,
        help='Order quantity (positive number)'
    )

    parser.add_argument(
        '--price',
        help='Order price (required for LIMIT orders)'
    )

    args = parser.parse_args()

    try:
        # Validate inputs
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)

        price = None
        if order_type == 'LIMIT':
            if not args.price:
                parser.error("--price is required for LIMIT orders")
            price = validate_price(args.price)
        elif args.price:
            logger.warning("Price provided for MARKET order will be ignored")

        # Initialize client and order manager
        client = BinanceClient()
        order_manager = OrderManager(client)

        # Print order summary
        print("\n=== Order Request Summary ===")
        print(f"Symbol: {symbol}")
        print(f"Side: {side}")
        print(f"Type: {order_type}")
        print(f"Quantity: {quantity}")
        if price:
            print(f"Price: {price}")
        print("============================\n")

        # Place order
        order_response = order_manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        # Print order response
        print("=== Order Response ===")
        print(f"Order ID: {order_response.get('orderId')}")
        print(f"Symbol: {order_response.get('symbol')}")
        print(f"Status: {order_response.get('status')}")
        print(f"Executed Qty: {order_response.get('executedQty')}")
        print(f"Avg Price: {order_response.get('avgPrice', 'N/A')}")
        print(f"Side: {order_response.get('side')}")
        print(f"Type: {order_response.get('type')}")
        print(f"Time: {order_response.get('time')}")
        print("=====================\n")

        if order_response.get('status') == 'FILLED':
            print("✅ Order filled successfully!")
        elif order_response.get('status') in ['NEW', 'PARTIALLY_FILLED']:
            print("⏳ Order placed and is active.")
        else:
            print(f"ℹ️  Order status: {order_response.get('status')}")

    except ValueError as e:
        logger.error(f"Validation error: {e}")
        print(f"❌ Error: {e}")
        sys.exit(1)
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"❌ An unexpected error occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()