import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3, 4],), [1, 3, 6, 10], id="sample"),
        pytest.param(([-7],), [-7], id="single"),
        pytest.param(([3, -3, 0, 2, -5],), [3, 0, 0, 2, -3], id="cancellations"),
        pytest.param(([0, 0, 0, 0, 0],), [0, 0, 0, 0, 0], id="zeroes"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.runningSum(*args)
    assert list(actual) == expected


def test_large_input(solution):
    num = 1_000
    assert list(solution.runningSum([10**6] * num)) == list(range(10**6, (num + 1) * 10**6, 10**6))
