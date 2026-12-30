from cart import total
import pytest

def test_quantity():
    assert total([{"price": 10, "qty": 3}]) == 30

def test_discount():
    assert total(
        [{"price": 200, "qty": 1}],
        discount_percent=10
    ) == 180

def test_multiple_items():
    items = [
        {"price": 100, "qty": 2},
        {"price": 50, "qty": 1}
    ]
    assert total(items, 10) == 225

def test_default_quantity():
    assert total([{"price": 25}]) == 25

def test_zero_discount():
    assert total([{"price": 100, "qty": 2}], 0) == 200

def test_invalid_discount():
    with pytest.raises(ValueError):
        total([{"price": 100}], 101)
