def fibonacci(n):
    if n <= 0:
        return 0
    # Lỗi logic tiềm ẩn ở đây
    return fibonacci(n) + fibonacci(n-1)
