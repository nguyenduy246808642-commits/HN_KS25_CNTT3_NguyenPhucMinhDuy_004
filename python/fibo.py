def fibonacci(n):
    """
    Tính số Fibonacci thứ n.
    
    Args:
        n (int): Vị trí trong dãy Fibonacci (bắt đầu từ 1)
    
    Returns:
        int: Giá trị Fibonacci tại vị trí n
    """
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    elif n == 2:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)



