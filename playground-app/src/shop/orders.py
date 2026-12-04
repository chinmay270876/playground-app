from dataclasses import dataclass, field
from decimal import Decimal
from enum import Enum
from typing import Any

from shop.cart import Cart, CartItem
from shop.inventory import Inventory, OutOfStockError
from shop.pricing import add_tax, apply_discount, line_total, round_money
from shop.utils import clean_note, parse_price


class OrderStatus(Enum):
    PENDING = "pending"
    PAID = "paid"
    SHIPPED = "shipped"
    CANCELLED = "cancelled"


_ALLOWED: dict[OrderStatus, set[OrderStatus]] = {
    OrderStatus.PENDING: {OrderStatus.PAID, OrderStatus.CANCELLED},
    OrderStatus.PAID: {OrderStatus.SHIPPED, OrderStatus.CANCELLED},
    OrderStatus.SHIPPED: set(),
    OrderStatus.CANCELLED: set(),
}


@dataclass
class Order:
    order_id: str
    items: list[CartItem]
    status: OrderStatus = OrderStatus.PENDING
    note: str = ""
    history: list[OrderStatus] = field(default_factory=list)

    def total(self, discount_percent: int = 0, tax_rate: Decimal = Decimal("0")) -> Decimal:
        subtotal = sum(
            (line_total(item.unit_price, item.quantity) for item in self.items),
            Decimal(0),
        )
        discounted = apply_discount(round_money(subtotal), discount_percent)
        return add_tax(discounted, tax_rate)

    def transition(self, new_status: OrderStatus) -> None:
        if new_status not in _ALLOWED[self.status]:
            raise ValueError(f"cannot go from {self.status.value} to {new_status.value}")
        self.history.append(self.status)
        self.status = new_status


def create_order(
    order_id: str, cart: Cart, inventory: Inventory, note: str | None = None
) -> Order:
    if not cart.items:
        raise ValueError("cart is empty")
    for item in cart.items:
        if not inventory.has_stock(item.sku, item.quantity):
            raise OutOfStockError(item.sku)
    for item in cart.items:
        inventory.remove(item.sku, item.quantity)
    return Order(order_id=order_id, items=list(cart.items), note=clean_note(note))


def order_from_dict(data: dict[str, Any]) -> Order:
    items = [
        CartItem(
            sku=str(item["sku"]),
            unit_price=parse_price(str(item["unit_price"])),
            quantity=int(item["quantity"]),
        )
        for item in data["items"]
    ]
    return Order(
        order_id=str(data["order_id"]),
        items=items,
        note=clean_note(data.get("note")),
    )
