from decimal import Decimal

import pytest

from shop.cart import Cart
from shop.inventory import Inventory, OutOfStockError
from shop.orders import Order, OrderStatus, create_order, order_from_dict


def make_cart() -> Cart:
    cart = Cart()
    cart.add_item("A", Decimal("10.00"), 2)
    cart.add_item("B", Decimal("5.00"), 1)
    return cart


def test_create_order_deducts_stock():
    inv = Inventory({"A": 5, "B": 2})
    create_order("O1", make_cart(), inv)
    assert inv.available("A") == 3
    assert inv.available("B") == 1


def test_create_order_out_of_stock_is_atomic():
    inv = Inventory({"A": 5, "B": 0})
    with pytest.raises(OutOfStockError):
        create_order("O1", make_cart(), inv)
    assert inv.available("A") == 5


def test_create_order_empty_cart():
    with pytest.raises(ValueError):
        create_order("O1", Cart(), Inventory())


def test_create_order_note_none_becomes_empty():
    order = create_order("O1", make_cart(), Inventory({"A": 5, "B": 5}), note=None)
    assert order.note == ""


def test_create_order_note_is_stripped():
    order = create_order("O1", make_cart(), Inventory({"A": 5, "B": 5}), note="  gift  ")
    assert order.note == "gift"


def test_new_order_is_pending():
    order = create_order("O1", make_cart(), Inventory({"A": 5, "B": 5}))
    assert order.status is OrderStatus.PENDING


def test_total_plain():
    order = create_order("O1", make_cart(), Inventory({"A": 5, "B": 5}))
    assert order.total() == Decimal("25.00")


def test_total_with_discount_and_tax():
    order = create_order("O1", make_cart(), Inventory({"A": 5, "B": 5}))
    assert order.total(discount_percent=10, tax_rate=Decimal("0.10")) == Decimal("24.75")


def test_transition_pending_to_paid():
    order = Order("O1", [])
    order.transition(OrderStatus.PAID)
    assert order.status is OrderStatus.PAID
    assert order.history == [OrderStatus.PENDING]


def test_transition_invalid():
    order = Order("O1", [])
    with pytest.raises(ValueError):
        order.transition(OrderStatus.SHIPPED)


def test_cancelled_is_terminal():
    order = Order("O1", [])
    order.transition(OrderStatus.CANCELLED)
    with pytest.raises(ValueError):
        order.transition(OrderStatus.PAID)


def test_order_from_dict():
    order = order_from_dict(
        {
            "order_id": "O9",
            "note": " rush ",
            "items": [{"sku": "A", "unit_price": "$3.50", "quantity": 2}],
        }
    )
    assert order.order_id == "O9"
    assert order.note == "rush"
    assert order.items[0].quantity == 2
    assert order.total() == Decimal("7.00")


def test_order_from_dict_without_note():
    order = order_from_dict({"order_id": "O9", "items": []})
    assert order.note == ""


def test_order_from_dict_missing_field():
    with pytest.raises(KeyError):
        order_from_dict({"items": []})
