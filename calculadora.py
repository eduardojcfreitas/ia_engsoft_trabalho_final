"""Módulo simples de operações matemáticas básicas."""

def add(a, b):
    """Retorna a + b."""
    return a + b


def subtract(a, b):
    """Retorna a - b."""
    return a - b


def multiply(a, b):
    """Retorna a * b."""
    return a * b


def divide(a, b):
    """Retorna a / b. Lança ValueError se b for zero."""
    if b == 0:
        raise ValueError("Divisão por zero não é permitida")
    return a / b


def power(a, b):
    """Retorna a ** b (potência)."""
    return a ** b


__all__ = ["add", "subtract", "multiply", "divide", "power"]
