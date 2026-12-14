import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([10, 15, 20],), 15, id="sample"),
        pytest.param(([1, 100, 1, 1, 1, 100, 1, 1, 100, 1],), 6, id="mixed"),
        pytest.param(([0, 7],), 0, id="two"),
        pytest.param(([9, 1, 9, 1],), 2, id="skip-first"),
        pytest.param(([0, 0, 0, 0],), 0, id="all-free"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.minCostClimbingStairs(*args)
    assert type(actual) is int and actual == expected
