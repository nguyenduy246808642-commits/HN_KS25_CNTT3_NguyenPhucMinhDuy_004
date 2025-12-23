"""
Unit tests cho hàm fibonacci trong fibo.py

Sử dụng pytest framework để kiểm thử các trường hợp:
- Trường hợp cơ bản
- Trường hợp biên (số âm, số 0, số lớn)
"""

import pytest

from fibonacci import fibonacci


class TestFibonacci:
    """Tests for the ``fibonacci`` function."""

    def test_fibonacci_basic_case_1(self):
        """fibonacci(1) == 1"""
        assert fibonacci(1) == 1

    def test_fibonacci_basic_case_2(self):
        """fibonacci(2) == 1"""
        assert fibonacci(2) == 1

    def test_fibonacci_basic_case_5(self):
        """fibonacci(5) == 5"""
        assert fibonacci(5) == 5

    def test_fibonacci_basic_case_3(self):
        """fibonacci(3) == 2"""
        assert fibonacci(3) == 2

    def test_fibonacci_basic_case_4(self):
        """fibonacci(4) == 3"""
        assert fibonacci(4) == 3

    def test_fibonacci_basic_case_6(self):
        """fibonacci(6) == 8"""
        assert fibonacci(6) == 8

    def test_fibonacci_basic_case_7(self):
        """fibonacci(7) == 13"""
        assert fibonacci(7) == 13

    def test_fibonacci_edge_case_zero(self):
        """fibonacci(0) == 0"""
        assert fibonacci(0) == 0

    def test_fibonacci_edge_case_negative_1(self):
        """fibonacci(-1) == 0"""
        assert fibonacci(-1) == 0

    def test_fibonacci_edge_case_negative_5(self):
        """fibonacci(-5) == 0"""
        assert fibonacci(-5) == 0

    def test_fibonacci_edge_case_large_20(self):
        """fibonacci(20) == 6765"""
        assert fibonacci(20) == 6765

    def test_fibonacci_edge_case_large_15(self):
        """fibonacci(15) == 610"""
        assert fibonacci(15) == 610

    def test_fibonacci_edge_case_large_10(self):
        """fibonacci(10) == 55"""
        assert fibonacci(10) == 55


# Test với pytest parametrize để test nhiều giá trị cùng lúc
@pytest.mark.parametrize("n, expected", [
    (1, 1),
    (2, 1),
    (3, 2),
    (4, 3),
    (5, 5),
    (6, 8),
    (7, 13),
    (8, 21),
    (9, 34),
    (10, 55),
])
def test_fibonacci_parametrized(n, expected):
    """Test fibonacci với nhiều giá trị sử dụng parametrize"""
    assert fibonacci(n) == expected


@pytest.mark.parametrize("n, expected", [
    (0, 0),
    (-1, 0),
    (-5, 0),
    (-10, 0),
])
def test_fibonacci_edge_cases_parametrized(n, expected):
    """Test các trường hợp biên với số âm và số 0"""
    assert fibonacci(n) == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])


