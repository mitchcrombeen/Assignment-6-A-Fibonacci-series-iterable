"""test the fibonacci iterable"""

import pytest
from fibonacci import Fibonacci

def test_raises_value_error_if_not_given_integer():
    """If constructed with a value other than an integer, the Fibonacci constructor should raise a ValueError."""
    with pytest.raises(ValueError):
        Fibonacci("ten")
