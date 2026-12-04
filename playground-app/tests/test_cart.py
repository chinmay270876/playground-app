from decimal import Decimal

import pytest

from shop.cart import Cart, CartItem


def test_add_new_item():
    cart = Cart()
    cart.add_item("A", Decimal("10.00"), 2)
    assert cart.items == [CartItem("A", Decimal("10.00"), 2)]


def test_add_same_sku_merges_quantity():
    cart = Cart()
    cart.add_item("A", Decimal("10.00"), 2)
    cart.add_item("A", Decimal("10.00"), 3)
    assert len(cart.items) == 1
    assert cart.items[0].quantity == 5


def test_add_item_default_quantity_is_one():
    cart = Cart()
    cart.add_item("A", Decimal("1.00"))
    assert cart.total_items() == 1


def test_add_item_invalid_quantity():
    with pytest.raises(ValueError):
        Cart().add_item("A", Decimal("1.00"), 0)


def test_total_items_across_lines():
    cart = Cart()
    cart.add_item("A", Decimal("1.00"), 2)
    cart.add_item("B", Decimal("2.00"), 3)
    cart.add_item("C", Decimal("3.00"), 1)
    assert cart.total_items() == 6


def test_total_items_empty():
    assert Cart().total_items() == 0


def test_subtotal():
    cart = Cart()
    cart.add_item("A", Decimal("10.00"), 2)
    cart.add_item("B", Decimal("5.50"), 1)
    assert cart.subtotal() == Decimal("25.50")


def test_subtotal_empty():
    assert Cart().subtotal() == Decimal("0.00")


def test_remove_item():
    cart = Cart()
    cart.add_item("A", Decimal("1.00"))
    cart.add_item("B", Decimal("2.00"))
    cart.remove_item("A")
    assert [i.sku for i in cart.items] == ["B"]


def test_remove_missing_item():
    with pytest.raises(KeyError):
        Cart().remove_item("nope")


def test_carts_do_not_share_state():
    first = Cart()
    first.add_item("A", Decimal("1.00"))
    second = Cart()
    assert second.items == []


def test_constructor_uses_given_items():
    cart = Cart([CartItem("A", Decimal("2.00"), 4)])
    assert cart.total_items() == 4


def test_clear():
    cart = Cart()
    cart.add_item("A", Decimal("1.00"))
    cart.clear()
    assert cart.items == []
