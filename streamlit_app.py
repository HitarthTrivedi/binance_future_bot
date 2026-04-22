import streamlit as st
import sys
import os
from bot.orders import OrderManager
from bot.client import BinanceClient
from bot.validators import (
    validate_symbol, validate_side, validate_order_type,
    validate_quantity, validate_price
)
from bot.logging_config import setup_logger

logger = setup_logger(__name__)

def main():
    st.set_page_config(
        page_title="Binance Futures Testnet Trading Bot",
        page_icon="📈",
        layout="centered"
    )

    st.title("📈 Binance Futures Testnet Trading Bot")
    st.markdown("Place market and limit orders on Binance Futures Testnet (USDT-M)")

    # Sidebar for API status
    with st.sidebar:
        st.header("API Status")
        try:
            # Check if API keys are available
            api_key = os.getenv('BINANCE_API_KEY')
            api_secret = os.getenv('BINANCE_API_SECRET')
            if api_key and api_secret:
                st.success("✅ API Keys Loaded")
                # Test connection
                client = BinanceClient()
                account_info = client.get_account_info()
                st.success("✅ Connected to Binance Testnet")
            else:
                st.error("❌ API Keys Not Found")
                st.info("Please set BINANCE_API_KEY and BINANCE_API_SECRET in your .env file")
        except Exception as e:
            st.error(f"❌ Connection Error: {str(e)}")

    # Main form
    with st.form("order_form"):
        st.subheader("Place New Order")

        col1, col2 = st.columns(2)

        with col1:
            symbol = st.text_input(
                "Symbol",
                value="BTCUSDT",
                help="Trading symbol (e.g., BTCUSDT)",
                max_chars=12
            ).upper()

            side = st.selectbox(
                "Side",
                options=["BUY", "SELL"],
                help="Order side"
            )

        with col2:
            order_type = st.selectbox(
                "Order Type",
                options=["MARKET", "LIMIT"],
                help="Order type"
            )

            quantity = st.number_input(
                "Quantity",
                min_value=0.000001,
                value=0.001,
                step=0.001,
                format="%.6f",
                help="Order quantity"
            )

        # Price input (only for LIMIT orders)
        price = None
        if order_type == "LIMIT":
            price = st.number_input(
                "Price",
                min_value=0.01,
                value=0.01,
                step=0.01,
                format="%.2f",
                help="Order price (required for LIMIT orders)"
            )
        else:
            st.info("Price not required for MARKET orders")

        submitted = st.form_submit_button("Place Order", type="primary")

    # Handle form submission
    if submitted:
        try:
            # Validate inputs
            validated_symbol = validate_symbol(symbol)
            validated_side = validate_side(side)
            validated_order_type = validate_order_type(order_type)
            validated_quantity = validate_quantity(quantity)

            validated_price = None
            if order_type == "LIMIT":
                if price is None:
                    st.error("Price is required for LIMIT orders")
                    return
                validated_price = validate_price(price)

            # Show order summary
            with st.expander("Order Request Summary", expanded=True):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Symbol:** {validated_symbol}")
                    st.write(f"**Side:** {validated_side}")
                    st.write(f"**Type:** {validated_order_type}")
                with col2:
                    st.write(f"**Quantity:** {validated_quantity}")
                    if validated_price:
                        st.write(f"**Price:** {validated_price}")

            # Initialize client and place order
            with st.spinner("Placing order..."):
                client = BinanceClient()
                order_manager = OrderManager(client)

                order_response = order_manager.place_order(
                    symbol=validated_symbol,
                    side=validated_side,
                    order_type=validated_order_type,
                    quantity=validated_quantity,
                    price=validated_price
                )

            # Show order response
            st.success("✅ Order placed successfully!")

            with st.expander("Order Response Details", expanded=True):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Order ID:** {order_response.get('orderId')}")
                    st.write(f"**Symbol:** {order_response.get('symbol')}")
                    st.write(f"**Status:** {order_response.get('status')}")
                    st.write(f"**Side:** {order_response.get('side')}")
                with col2:
                    st.write(f"**Type:** {order_response.get('type')}")
                    st.write(f"**Executed Qty:** {order_response.get('executedQty')}")
                    st.write(f"**Avg Price:** {order_response.get('avgPrice', 'N/A')}")
                    st.write(f"**Time:** {order_response.get('time', 'N/A')}")

            # Status message
            status = order_response.get('status')
            if status == 'FILLED':
                st.success("🎉 Order filled completely!")
            elif status in ['NEW', 'PARTIALLY_FILLED']:
                st.info("⏳ Order placed and is active.")
            else:
                st.info(f"ℹ️ Order status: {status}")

        except ValueError as e:
            logger.error(f"Validation error: {e}")
            st.error(f"❌ Validation Error: {e}")
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            st.error(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()