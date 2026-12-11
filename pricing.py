"""Order pricing for the webshop."""

BULK_THRESHOLD = 10
BULK_DISCOUNT = 0.10
VAT_RATE = 0.19


def subtotal(unit_price: float, quantity: int) -> float:
    """Net price for `quantity` items, with the bulk discount from 10 items on.

    Args:
        unit_price: Price per item
        quantity: Number of items (must be >= 1)

    Raises:
        ValueError: If quantity is less than 1
    """
    if quantity < 1:
        raise ValueError("Quantity must be at least 1")
    total = unit_price * quantity
    if quantity >= BULK_THRESHOLD:
        total *= 1 - BULK_DISCOUNT
    return round(total, 2)


def gross(unit_price: float, quantity: int) -> float:
    """Price including VAT."""
    return round(subtotal(unit_price, quantity) * (1 + VAT_RATE), 2)
