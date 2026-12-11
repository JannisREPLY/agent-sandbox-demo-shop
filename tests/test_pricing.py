from pricing import gross, subtotal


def test_no_discount_below_threshold():
    assert subtotal(5.00, 9) == 45.00


def test_discount_from_ten_items():
    assert subtotal(5.00, 10) == 50.00


def test_discount_above_threshold():
    assert subtotal(5.00, 20) == 90.00


def test_vat_on_discounted_price():
    assert gross(5.00, 10) == 59.5


def test_negative_quantity_raises_error():
    try:
        subtotal(5.00, -3)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass


def test_zero_quantity_raises_error():
    try:
        subtotal(5.00, 0)
        assert False, "Should have raised ValueError"
    except ValueError:
        pass
