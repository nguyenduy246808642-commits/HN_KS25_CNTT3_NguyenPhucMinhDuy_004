# Renamed from 'fibo.py' to 'fibonacci.py' for clarity.
# Note: function name preserved; file renamed for readability.
def fibonacci(n: int) -> int:
    """Return the Fibonacci number at position ``n`` (1-based).

    Args:
        n: Position in the Fibonacci sequence (starts at 1).

    Returns:
        The Fibonacci number at position ``n``.
    """
    if n <= 0:
        return 0

    if n in (1, 2):
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)
