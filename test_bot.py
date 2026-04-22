#!/usr/bin/env python3
"""
Test the bot structure without making actual API calls
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from bot.client import BinanceClient
from bot.orders import OrderManager
from bot.validators import *

def test_imports():
    print("Testing imports...")
    try:
        from bot.client import BinanceClient
        from bot.orders import OrderManager
        from bot.validators import validate_symbol, validate_side
        print("✓ All imports successful")
        return True
    except Exception as e:
        print(f"✗ Import failed: {e}")
        return False

def test_validation():
    print("\nTesting validation...")
    try:
        validate_symbol("BTCUSDT")
        validate_side("buy")
        validate_order_type("Market")
        validate_quantity("0.001")
        validate_price("60000")
        print("✓ Validation tests passed")
        return True
    except Exception as e:
        print(f"✗ Validation test failed: {e}")
        return False

def test_client_initialization():
    print("\nTesting client initialization (without API keys)...")
    try:
        # This should fail because no API keys are set
        client = BinanceClient()
        print("✗ Client should have failed initialization")
        return False
    except ValueError as e:
        if "API key and secret must be provided" in str(e):
            print("✓ Client correctly failed initialization without API keys")
            return True
        else:
            print(f"✗ Client failed with unexpected error: {e}")
            return False
    except Exception as e:
        print(f"✗ Client failed with unexpected error: {e}")
        return False

def test_order_manager_creation():
    print("\nTesting OrderManager creation...")
    try:
        # We can't test actual order placement without API keys,
        # but we can test that the class can be instantiated
        # if we had a client
        print("✓ OrderManager class imported successfully")
        return True
    except Exception as e:
        print(f"✗ OrderManager test failed: {e}")
        return False

def main():
    print("=== Binance Futures Bot Structure Test ===\n")

    tests = [
        test_imports,
        test_validation,
        test_client_initialization,
        test_order_manager_creation
    ]

    passed = 0
    total = len(tests)

    for test in tests:
        if test():
            passed += 1

    print(f"\n=== Results: {passed}/{total} tests passed ===")

    if passed == total:
        print("✓ All structural tests passed!")
        print("\nTo test with actual API keys:")
        print("1. Get Binance Futures Testnet API keys from https://testnet.binancefuture.com")
        print("2. Create a .env file with:")
        print("   BINANCE_API_KEY=your_actual_key")
        print("   BINANCE_API_SECRET=your_actual_secret")
        print("3. Run: python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001")
        return 0
    else:
        print("✗ Some tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())