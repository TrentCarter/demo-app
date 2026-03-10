"""Tests for utils module."""
from src.utils import is_even, clamp


def test_is_even():
    assert is_even(4) is True
    assert is_even(3) is False


def test_clamp():
    assert clamp(5, 0, 10) == 5
    assert clamp(-1, 0, 10) == 0
    assert clamp(15, 0, 10) == 10
