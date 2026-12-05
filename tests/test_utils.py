import random
from decimal import Decimal

import pytest

from shop.utils import chunk, clean_note, format_money, parse_price, slugify


def test_parse_price_plain():
    assert parse_price("19.99") == Decimal("19.99")


def test_parse_price_with_symbol_and_commas():
    assert parse_price("$1,299.50") == Decimal("1299.50")


def test_parse_price_invalid():
    with pytest.raises(ValueError):
        parse_price("abc")


def test_format_money_basic():
    assert format_money(Decimal("5")) == "$5.00"


def test_format_money_thousands():
    assert format_money(Decimal("1234.5")) == "$1,234.50"


def test_slugify():
    assert slugify("Red Running Shoes") == "red-running-shoes"


def test_slugify_extra_whitespace():
    assert slugify("  Hello   World ") == "hello-world"


def test_chunk_even():
    assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]


def test_chunk_remainder():
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


def test_chunk_invalid_size():
    with pytest.raises(ValueError):
        chunk([1, 2], 0)


def test_clean_note_none():
    assert clean_note(None) == ""


def test_clean_note_strips():
    assert clean_note("  hi  ") == "hi"


def test_flaky_random_threshold():
    assert random.random() < 0.67
