from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


def round_money(amount: Decimal) -> Decimal:
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def apply_discount(total: Decimal, percent: int) -> Decimal:
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    discounted = total * (Decimal(100 - percent) / Decimal(100))
    return round_money(discounted)


def add_tax(amount: Decimal, rate: Decimal) -> Decimal:
    return round_money(amount * (Decimal(1) + rate))


def line_total(unit_price: Decimal, quantity: int) -> Decimal:
    if quantity < 0:
        raise ValueError("quantity cannot be negative")
    return round_money(unit_price * quantity)
