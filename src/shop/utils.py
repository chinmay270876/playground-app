import os
from decimal import Decimal, InvalidOperation
from typing import TypeVar

T = TypeVar("T")


def parse_price(text: str) -> Decimal:
    """Parse strings like '$1,299.50' into a Decimal."""
    cleaned = text.strip().replace("$", "").replace(",", "")
    try:
        return Decimal(cleaned)
    except InvalidOperation as exc:
        raise ValueError(f"invalid price: {text!r}") from exc


def format_money(amount: Decimal) -> str:
    return f"${amount:,.2f}"


def slugify(name: str) -> str:
    return "-".join(name.lower().split())


def chunk(items: list[T], size: int) -> list[list[T]]:
    if size <= 0:
        raise ValueError("size must be positive")
    return [items[i : i + size] for i in range(0, len(items), size)]


def clean_note(note: str | None) -> str:
    if note is None:
        return ""
    return note.strip()
