class OutOfStockError(Exception):
    """Raised when a requested quantity is not available."""


class Inventory:
    def __init__(self, stock: dict[str, int] | None = None) -> None:
        self._stock: dict[str, int] = dict(stock) if stock else {}

    def add(self, sku: str, qty: int) -> None:
        if qty <= 0:
            raise ValueError("qty must be positive")
        self._stock[sku] = self._stock.get(sku, 0) + qty

    def remove(self, sku: str, qty: int) -> None:
        if qty <= 0:
            raise ValueError("qty must be positive")
        if self.available(sku) < qty:
            raise OutOfStockError(sku)
        self._stock[sku] -= qty

    def available(self, sku: str) -> int:
        return self._stock.get(sku, 0)

    def has_stock(self, sku: str, qty: int) -> bool:
        return self.available(sku) >= qty

    def low_stock(self, threshold: int = 5) -> list[str]:
        return sorted(sku for sku, qty in self._stock.items() if qty <= threshold)
