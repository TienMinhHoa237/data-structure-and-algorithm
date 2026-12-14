import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 1, 1, 2, 2, 3], 2), [1, 2], id="sample"),
        pytest.param(([1], 1), [1], id="single"),
        pytest.param(([-1, -1, 0, 0, 0, 9, 8], 2), [0, -1], id="negative-and-zero"),
        pytest.param(([4, 3, 2], 3), [2, 3, 4], id="all-distinct"),
        pytest.param(([9, -2, 9, -2, 8, -2], 1), [-2], id="frequency-not-value"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.topKFrequent(*args)
    assert sorted(actual) == sorted(expected)
