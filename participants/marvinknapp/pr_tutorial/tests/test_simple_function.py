from pr_tutorial.simple_functions import factorial, is_prime
import pytest

def test_factorial_3():
    """Simplest test for one crete case"""

    assert factorial(3) == 6

@pytest.mark.parametrize(
    "value, expected",
    [
        (1, False),
        (2, True),
        (3, True),
        (4, False),
        (5, True),
        (6, False),
        (7, True),
        (8, False),
        (9, False),
        (10, False),
        (11, True),
    ]
)
def test_is_prime(value, expected):
    """Test for is_prime function with multiple cases"""
    
    assert is_prime(value) == expected