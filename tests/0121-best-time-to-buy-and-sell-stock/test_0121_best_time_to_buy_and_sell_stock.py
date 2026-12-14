import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([7, 1, 5, 3, 6, 4],), 5, id="sample"),
        pytest.param(([7, 6, 4, 3, 1],), 0, id="decreasing"),
        pytest.param(([5],), 0, id="singleton"),
        pytest.param(([3, 9, 0, 2],), 6, id="late-minimum"),
        pytest.param(([5, 0, 0, 4],), 4, id="zero-buy"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.maxProfit(*args)
    assert type(actual) is int and actual == expected
