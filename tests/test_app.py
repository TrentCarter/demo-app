"""Tests for app module."""
import pytest
from src.app import greet, add


def test_greet_returns_hello():
    assert greet("World") == "Hello, World!"


def test_greet_empty_raises():
    with pytest.raises(ValueError):
        greet("")


def test_add():
    assert add(2, 3) == 5
