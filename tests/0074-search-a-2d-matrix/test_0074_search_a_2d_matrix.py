import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]], 3), True, id="sample"),
        pytest.param(([[1, 3, 5], [10, 11, 16]], 7), False, id="between-rows"),
        pytest.param(([[1, 3, 5], [10, 11, 16]], 10), True, id="row-boundary"),
        pytest.param(([[1, 3, 5]], 5), True, id="single-row"),
        pytest.param(([[-3], [0], [5]], -3), True, id="single-column"),
        pytest.param(([[2]], 9), False, id="singleton-miss"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.searchMatrix(*args)
    assert actual is expected
