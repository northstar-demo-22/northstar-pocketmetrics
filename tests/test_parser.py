import pytest

from pocketmetrics.parser import parse_amount


def test_plain_amount():
    assert parse_amount("$1,234.56") == 1234.56


def test_negative_amount():
    assert parse_amount("-$12.00") == -12.0


def test_invalid_amount():
    with pytest.raises(ValueError):
        parse_amount("not-an-amount")

def test_parenthesized_refund();
    assert parse_amount("($1,234.56)") == -1234.56
