
from decimal import Decimal


def calculate_market_value(quantity, price):
    """
    Calculate the market value of an investment position.
    """
    return Decimal(str(quantity)) * Decimal(str(price))


def test_market_value():
    result = calculate_market_value(10, 200)

    assert result == Decimal("2000")


def test_market_value_with_decimals():
    result = calculate_market_value(10, 125.50)

    assert result == Decimal("1255.00")


def test_zero_quantity():
    result = calculate_market_value(0, 200)

    assert result == Decimal("0")
