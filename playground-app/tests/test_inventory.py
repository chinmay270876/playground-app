import pytest

from shop.inventory import Inventory, OutOfStockError


def test_add_new_sku():
    inv = Inventory()
    inv.add("A", 3)
    assert inv.available("A") == 3


def test_add_increments():
    inv = Inventory({"A": 2})
    inv.add("A", 3)
    assert inv.available("A") == 5


def test_add_invalid_qty():
    with pytest.raises(ValueError):
        Inventory().add("A", 0)


def test_remove_reduces():
    inv = Inventory({"A": 5})
    inv.remove("A", 2)
    assert inv.available("A") == 3


def test_remove_too_many():
    inv = Inventory({"A": 1})
    with pytest.raises(OutOfStockError):
        inv.remove("A", 2)


def test_remove_unknown_sku():
    with pytest.raises(OutOfStockError):
        Inventory().remove("ZZZ", 1)


def test_available_unknown_sku_is_zero():
    assert Inventory().available("ZZZ") == 0


def test_has_stock_exact_boundary():
    inv = Inventory({"A": 3})
    assert inv.has_stock("A", 3) is True


def test_has_stock_not_enough():
    inv = Inventory({"A": 3})
    assert inv.has_stock("A", 4) is False


def test_low_stock_sorted():
    inv = Inventory({"B": 2, "A": 5, "C": 50})
    assert inv.low_stock() == ["A", "B"]


def test_low_stock_custom_threshold():
    inv = Inventory({"A": 10, "B": 20})
    assert inv.low_stock(threshold=10) == ["A"]


def test_initial_stock_is_copied():
    source = {"A": 1}
    inv = Inventory(source)
    source["A"] = 99
    assert inv.available("A") == 1
