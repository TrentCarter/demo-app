"""Utility functions."""


def is_even(n: int) -> bool:
    """Check if a number is even."""
    return n % 2 == 0


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Clamp a value between min and max."""
    return max(min_val, min(max_val, value))
