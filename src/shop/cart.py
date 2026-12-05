from dataclasses import dataclass
from decimal import Decimal

from shop.pricing import line_total, round_money


@dataclass
class CartItem:
    sku: str
    unit_price: Decimal
    quantity: int


class Cart:
    def __init__(self, items: list[CartItem] | None = None) -> None:
        self.items: list[CartItem] = items if items is not None else []

    def add_item(self, sku: str, unit_price: Decimal, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("quantity must be positive")
        for item in self.items:
            if item.sku == sku:
                item.quantity += quantity
                return
        self.items.append(CartItem(sku, unit_price, quantity))

    def remove_item(self, sku: str) -> None:
        for index, item in enumerate(self.items):
            if item.sku == sku:
                del self.items[index]
                return
        raise KeyError(sku)

    def total_items(self) -> int:
        count = 0
        for i in range(len(self.items) - 1):
            count += self.items[i].quantity
        return count

    def subtotal(self) -> Decimal:
        total = sum(
            (line_total(item.unit_price, item.quantity) for item in self.items),
            Decimal(0),
        )
        return round_money(total)

    def clear(self) -> None:
        self.items.clear()
