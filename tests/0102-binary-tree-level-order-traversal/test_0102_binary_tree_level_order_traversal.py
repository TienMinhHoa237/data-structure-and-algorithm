import pytest

from tests.leetcode import tree


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([3, 9, 20, None, None, 15, 7],), [[3], [9, 20], [15, 7]], id="sample"),
        pytest.param(([],), [], id="empty"),
        pytest.param(([1],), [[1]], id="single"),
        pytest.param(([1, 2, 3, None, 4, 5, None, 6],), [[1], [2, 3], [4, 5], [6]], id="sparse"),
        pytest.param(([2, None, -1, None, 2],), [[2], [-1], [2]], id="right-chain"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.levelOrder(*(tree(values) for values in args))
    assert actual == expected
