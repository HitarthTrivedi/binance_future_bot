#!/usr/bin/env python3
"""
Test validation functions
"""
from bot.validators import (
    validate_symbol, validate_side, validate_order_type,
    validate_quantity, validate_price
)

def test_validations():
    print("Testing validation functions...")

    # Test symbol validation
    try:
        validate_symbol("BTCUSDT")
        print("✓ Symbol validation passed for BTCUSDT")
    except Exception as e:
        print(f"✗ Symbol validation failed: {e}")

    try:
        validate_symbol("btcusdt")  # lowercase should fail
        print("✗ Symbol validation should have failed for lowercase")
    except ValueError:
        print("✓ Symbol validation correctly rejected lowercase")

    # Test side validation
    try:
        validate_side("BUY")
        print("✓ Side validation passed for BUY")
    except Exception as e:
        print(f"✗ Side validation failed: {e}")

    try:
        validate_side("sell")
        print("✓ Side validation passed for sell (converted to SELL)")
    except Exception as e:
        print(f"✗ Side validation failed: {e}")

    # Test order type validation
    try:
        validate_order_type("MARKET")
        print("✓ Order type validation passed for MARKET")
    except Exception as e:
        print(f"✗ Order type validation failed: {e}")

    try:
        validate_order_type("limit")
        print("✓ Order type validation passed for limit (converted to LIMIT)")
    except Exception as e:
        print(f"✗ Order type validation failed: {e}")

    # Test quantity validation
    try:
        validate_quantity("0.001")
        print("✓ Quantity validation passed for 0.001")
    except Exception as e:
        print(f"✗ Quantity validation failed: {e}")

    try:
        validate_quantity("-0.001")
        print("✗ Quantity validation should have failed for negative")
    except ValueError:
        print("✓ Quantity validation correctly rejected negative")

    # Test price validation
    try:
        validate_price("60000")
        print("✓ Price validation passed for 60000")
    except Exception as e:
        print(f"✗ Price validation failed: {e}")

    try:
        validate_price("0")
        print("✗ Price validation should have failed for zero")
    except ValueError:
        print("✓ Price validation correctly rejected zero")

if __name__ == "__main__":
    test_validations()