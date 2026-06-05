"""Arithmetic helpers — module docstring that must be stripped."""


def add(a, b):
    """Return the sum. This docstring must be gone after obfuscation."""
    return a + b


def mul(a, b):
    """Return the product."""
    result = 0
    for _ in range(b):
        result = add(result, a)
    return result
