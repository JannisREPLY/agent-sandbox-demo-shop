#!/usr/bin/env python3
"""Test script to verify the bulk discount fix."""

import pricing

def test_bulk_discount_at_threshold():
    """Test that bulk discount applies at exactly 10 items."""
    unit_price = 10.0

    # Test at 9 items (should NOT get discount)
    subtotal_9 = pricing.subtotal(unit_price, 9)
    expected_9 = round(10.0 * 9, 2)  # No discount
    assert subtotal_9 == expected_9, f"Expected {expected_9} for 9 items, got {subtotal_9}"
    print(f"✓ 9 items: {subtotal_9} (no discount)")

    # Test at 10 items (should get discount)
    subtotal_10 = pricing.subtotal(unit_price, 10)
    expected_10 = round(10.0 * 10 * 0.9, 2)  # 10% discount
    assert subtotal_10 == expected_10, f"Expected {expected_10} for 10 items, got {subtotal_10}"
    print(f"✓ 10 items: {subtotal_10} (with 10% discount)")

    # Test at 11 items (should get discount)
    subtotal_11 = pricing.subtotal(unit_price, 11)
    expected_11 = round(10.0 * 11 * 0.9, 2)  # 10% discount
    assert subtotal_11 == expected_11, f"Expected {expected_11} for 11 items, got {subtotal_11}"
    print(f"✓ 11 items: {subtotal_11} (with 10% discount)")

    # Test gross price at 10 items
    gross_10 = pricing.gross(unit_price, 10)
    expected_gross_10 = round(expected_10 * 1.19, 2)
    assert gross_10 == expected_gross_10, f"Expected {expected_gross_10} gross for 10 items, got {gross_10}"
    print(f"✓ 10 items gross: {gross_10}")

    print("\n✅ All tests passed! Bulk discount now correctly applies at 10 items.")

if __name__ == "__main__":
    test_bulk_discount_at_threshold()
