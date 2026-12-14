import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([0, 1, 0, 3, 12],), [1, 3, 12, 0, 0], id="sample"),
        pytest.param(([0, 0],), [0, 0], id="all-zeroes"),
        pytest.param(([3, 0, -1, 2, 0, -9],), [3, -1, 2, -9, 0, 0], id="stable"),
        pytest.param(([5, -1, 2],), [5, -1, 2], id="no-zeroes"),
        pytest.param(([0],), [0], id="singleton"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    solution.moveZeroes(*args)
    assert args[0] == expected
