import pytest

from tests.leetcode import tree_values


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),
            [3, 9, 20, None, None, 15, 7],
            id="sample",
        ),
        pytest.param(([-1], [-1]), [-1], id="single"),
        pytest.param(([3, 2, 1], [1, 2, 3]), [3, 2, None, 1], id="left-chain"),
        pytest.param(([1, 2, 3], [1, 2, 3]), [1, None, 2, None, 3], id="right-chain"),
        pytest.param(([1, 2, 4, 3, 5], [2, 4, 1, 5, 3]), [1, 2, 3, None, 4, 5], id="asymmetric"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.buildTree(*args)
    assert tree_values(actual) == expected
