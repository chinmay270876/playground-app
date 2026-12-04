from decimal import Decimal

import pytest

from shop.pricing import add_tax, apply_discount, line_total, round_money


def test_discount_ten_percent():
    assert apply_discount(Decimal("200.00"), 10) == Decimal("180.00")


def test_discount_zero_percent():
    assert apply_discount(Decimal("50.00"), 0) == Decimal("50.00")


def test_discount_full():
    assert apply_discount(Decimal("50.00"), 100) == Decimal("0.00")


def test_discount_rounds_to_cents():
    assert apply_discount(Decimal("19.99"), 15) == Decimal("16.99")


def test_discount_above_100_rejected():
    with pytest.raises(ValueError):
        apply_discount(Decimal("10.00"), 101)


def test_discount_negative_rejected():
    with pytest.raises(ValueError):
        apply_discount(Decimal("10.00"), -1)


def test_add_tax_simple():
    assert add_tax(Decimal("100.00"), Decimal("0.18")) == Decimal("118.00")


def test_add_tax_rounds():
    assert add_tax(Decimal("19.99"), Decimal("0.07")) == Decimal("21.39")


def test_round_money_half_up_665():
    assert round_money(Decimal("2.665")) == Decimal("2.67")


def test_round_money_half_up_125():
    assert round_money(Decimal("0.125")) == Decimal("0.13")


def test_line_total():
    assert line_total(Decimal("4.50"), 3) == Decimal("13.50")


def test_line_total_zero_quantity():
    assert line_total(Decimal("4.50"), 0) == Decimal("0.00")


def test_line_total_negative_quantity():
    with pytest.raises(ValueError):
        line_total(Decimal("4.50"), -1)
