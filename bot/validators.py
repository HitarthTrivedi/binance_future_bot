import re
from bot.logging_config import setup_logger

logger = setup_logger(__name__)

def validate_symbol(symbol):
    """
    Validate trading symbol format (e.g., BTCUSDT).
    Should be uppercase letters and numbers, typically 6-12 characters.
    """
    if not isinstance(symbol, str):
        raise ValueError("Symbol must be a string")
    if not re.match(r'^[A-Z0-9]{6,12}$', symbol):
        raise ValueError(f"Invalid symbol format: {symbol}. Expected uppercase letters and numbers, 6-12 characters (e.g., BTCUSDT)")
    return symbol

def validate_side(side):
    """
    Validate order side (BUY or SELL).
    """
    side_upper = side.upper()
    if side_upper not in ['BUY', 'SELL']:
        raise ValueError(f"Invalid side: {side}. Must be 'BUY' or 'SELL'")
    return side_upper

def validate_order_type(order_type):
    """
    Validate order type (MARKET or LIMIT).
    """
    type_upper = order_type.upper()
    if type_upper not in ['MARKET', 'LIMIT']:
        raise ValueError(f"Invalid order type: {order_type}. Must be 'MARKET' or 'LIMIT'")
    return type_upper

def validate_quantity(quantity):
    """
    Validate order quantity (must be positive float).
    """
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be positive")
        return qty
    except ValueError as e:
        if "could not convert" in str(e):
            raise ValueError(f"Invalid quantity: {quantity}. Must be a positive number")
        else:
            raise

def validate_price(price):
    """
    Validate order price (must be positive float).
    """
    try:
        prc = float(price)
        if prc <= 0:
            raise ValueError("Price must be positive")
        return prc
    except ValueError as e:
        if "could not convert" in str(e):
            raise ValueError(f"Invalid price: {price}. Must be a positive number")
        else:
            raise