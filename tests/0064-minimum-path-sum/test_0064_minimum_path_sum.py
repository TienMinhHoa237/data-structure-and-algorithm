import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[1, 3, 1], [1, 5, 1], [4, 2, 1]],), 7, id="sample"),
        pytest.param(([[1, 2, 3], [4, 5, 6]],), 12, id="rectangle"),
        pytest.param(([[7]],), 7, id="one-cell"),
        pytest.param(([[3], [4], [1]],), 8, id="single-column"),
        pytest.param(([[1, 1, 9], [2, 9, 1], [2, 2, 1]],), 8, id="greedy-trap"),
        pytest.param(([[0, 0], [2, 0]],), 0, id="zeroes"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.minPathSum(*args)
    assert type(actual) is int and actual == expected
