from decimal import Decimal

import pytest

from budget import Budget

@pytest.mark.parametrize("base,extra,expected", [
    ("120.10", "9.90", "130.00"), ("25", "-4.50", "20.50"), ("0", "0", "0"),
])
def test_add(base, extra, expected):
    assert Budget.add(Decimal(base), Decimal(extra)) == Decimal(expected)

@pytest.mark.parametrize("total,count,expected", [
    ("100", 3, "33.33"), ("0.05", 2, "0.03"), ("0", 8, "0.00"),
])
def test_divide(total, count, expected):
    result = Budget.divide(Decimal(total), count)
    assert result == Decimal(expected)
    assert result.as_tuple().exponent == -2

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError, match="Число участников равно нулю"):
        Budget.divide(Decimal("100"), 0)

@pytest.mark.parametrize("amount,limit,expected", [
    ("99.99", "100", True), ("100", "100", True), ("100.01", "100", False),
])
def test_fits(amount, limit, expected):
    assert Budget.fits(Decimal(amount), Decimal(limit)) is expected
