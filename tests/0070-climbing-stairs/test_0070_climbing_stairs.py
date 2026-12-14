import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((1,), 1, id="one"),
        pytest.param((2,), 2, id="two"),
        pytest.param((3,), 3, id="three"),
        pytest.param((5,), 8, id="five"),
        pytest.param((45,), 1836311903, id="upper-bound"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.climbStairs(*args)
    assert type(actual) is int and actual == expected
