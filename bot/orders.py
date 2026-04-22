from bot.client import BinanceClient
from bot.logging_config import setup_logger

logger = setup_logger(__name__)

class OrderManager:
    """Manages order placement and validation"""

    def __init__(self, client: BinanceClient):
        self.client = client

    def place_order(self, symbol, side, order_type, quantity, price=None):
        """
        Place an order based on type.

        Args:
            symbol (str): Trading symbol (e.g., 'BTCUSDT')
            side (str): Order side ('BUY' or 'SELL')
            order_type (str): Order type ('MARKET' or 'LIMIT')
            quantity (float): Order quantity
            price (float, optional): Order price (required for LIMIT)

        Returns:
            dict: Order response from Binance
        """
        if order_type == 'MARKET':
            return self.client.create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
        elif order_type == 'LIMIT':
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            return self.client.create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )
        else:
            raise ValueError(f"Unsupported order type: {order_type}")