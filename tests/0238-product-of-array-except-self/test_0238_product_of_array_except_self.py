import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3, 4],), [24, 12, 8, 6], id="sample"),
        pytest.param(([-1, 1, 0, -3, 3],), [0, 0, 9, 0, 0], id="single-zero"),
        pytest.param(([0, 2, 0, -3],), [0, 0, 0, 0], id="two-zeroes"),
        pytest.param(([-2, -3],), [-3, -2], id="two-negatives"),
        pytest.param(([-1, 2, 3],), [6, -3, -2], id="single-negative"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.productExceptSelf(*args)
    assert actual == expected


def test_large_input(solution):
    assert solution.productExceptSelf([1] * 100_000) == [1] * 100_000
