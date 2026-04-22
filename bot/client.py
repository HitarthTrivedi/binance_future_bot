import os
from dotenv import load_dotenv
from binance.client import Client
from bot.logging_config import setup_logger

# Load environment variables from .env file
load_dotenv()

logger = setup_logger(__name__)

class BinanceClient:
    """Wrapper for Binance Futures Testnet client"""

    def __init__(self, api_key=None, api_secret=None, testnet=True):
        """
        Initialize the Binance client for Futures Testnet.

        Args:
            api_key (str): Binance API key. If None, reads from env.
            api_secret (str): Binance API secret. If None, reads from env.
            testnet (bool): Whether to use testnet. Defaults to True.
        """
        self.api_key = api_key or os.getenv('BINANCE_API_KEY')
        self.api_secret = api_secret or os.getenv('BINANCE_API_SECRET')

        if not self.api_key or not self.api_secret:
            raise ValueError("API key and secret must be provided or set in environment variables.")

        self.client = Client(
            api_key=self.api_key,
            api_secret=self.api_secret,
            testnet=testnet
        )

        # Override the base URL for futures testnet
        self.client.futures_url = 'https://testnet.binancefuture.com/fapi'

        logger.info("Binance Futures Testnet client initialized.")

    def create_order(self, symbol, side, type, quantity, price=None, timeInForce=None):
        """
        Create a futures order.

        Args:
            symbol (str): Trading symbol (e.g., 'BTCUSDT')
            side (str): Order side ('BUY' or 'SELL')
            type (str): Order type ('MARKET', 'LIMIT', etc.)
            quantity (float): Order quantity
            price (float, optional): Order price (required for LIMIT orders)
            timeInForce (str, optional): Time in force (e.g., 'GTC' for LIMIT orders)

        Returns:
            dict: Order response from Binance
        """
        params = {
            'symbol': symbol,
            'side': side,
            'type': type,
            'quantity': quantity
        }
        if price is not None:
            params['price'] = price
        if timeInForce is not None:
            params['timeInForce'] = timeInForce

        try:
            order = self.client.futures_create_order(**params)
            logger.info(f"Order placed: {order}")
            return order
        except Exception as e:
            logger.error(f"Error placing order: {e}")
            raise