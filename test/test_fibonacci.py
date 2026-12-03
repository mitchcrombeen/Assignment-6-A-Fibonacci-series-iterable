"""test the fibonacci iterable"""

import pytest
from fibonacci import Fibonacci

def test_raises_value_error_if_not_given_integer():
    """If constructed with a value other than an integer, the Fibonacci constructor
    should raise a ValueError."""
    with pytest.raises(ValueError):
        Fibonacci("ten")

def test_constructor_0_produces_default_list():
    """Given a constructor value of 0, the iterator should produce the values [0] if
    cast as a list."""
    assert list(Fibonacci(0)) == [0]

def test_constructor_1_produces_01():
    """Given a constructor value of 1, the iterator should produce the values [0, 1]
    if cast as a list."""
    assert list(Fibonacci(1)) == [0,1]

def test_constructor_2_produces_011():
    """Given a constructor value of 2, the iterator should produce the
    values [0, 1, 1]."""
    assert list(Fibonacci(2)) == [0,1,1]

def test_constructor_2_produces_01123():
    """
    Given a value of 4, the iterator should produce [0, 1, 1, 2, 3]
    """
    assert list(Fibonacci(4)) == [0,1,1,2,3]

def test_constructor_10_produces_0_1_1_2_3_5_8_13_21_34_55():
    """
    Given a value of 10, the iterator should produce
    [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
    """
    assert list(Fibonacci(10)) == [0,1,1,2,3,5,8,13,21,34,55]

def test_negative_values_produce_empty_list():
    """Given a negative value, the iterator should produce an empty list."""
    assert not list(Fibonacci(-1))
