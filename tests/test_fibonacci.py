import pytest
from src.fibonacci_excel import fib_classic, fib_optimize

def test_fib_classic_basic():
    assert fib_classic(0) == 0
    assert fib_classic(1) == 1
    assert fib_classic(5) == 5
    assert fib_classic(10) == 55

def test_fib_optimize_basic():
    assert fib_optimize(0) == 0
    assert fib_optimize(1) == 1
    assert fib_optimize(5) == 5
    assert fib_optimize(100) == 354224848179261915075  # проверка без переполнения

def test_fib_negative_input():
    with pytest.raises(ValueError):
        fib_classic(-1)
    with pytest.raises(ValueError):
        fib_optimize(-5)

def test_fib_consistency():
    for n in range(0, 20):
        assert fib_classic(n) == fib_optimize(n)