import pytest

from pr_tutorial.buggy_function import angle_to_sexigesimal

@pytest.mark.parametrize(
    "angle_in_degrees, expected",
    [
        (0, "0:0:0.000"),
        (15, "1:0:0.000"),
        (30, "2:0:0.000"),
        (45, "3:0:0.000"),
        (90, "6:0:0.000"),
        (180, "12:0:0.000"),
        (360, "24:0:0.000"),
        (361, "24:3:60.000"),
    ]
)
def test_angle_to_sexigesimal(angle_in_degrees, expected):
    """Test angle_to_sexigesimal function with multiple cases"""
    
    assert angle_to_sexigesimal(angle_in_degrees) == expected