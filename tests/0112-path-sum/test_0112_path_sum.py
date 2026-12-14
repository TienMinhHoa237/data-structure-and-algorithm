import pytest

from tests.leetcode import tree


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 22), True, id="sample"),
        pytest.param(([], 0), False, id="empty"),
        pytest.param(([1, 2], 1), False, id="root-not-terminal"),
        pytest.param(([-3], -3), True, id="single"),
        pytest.param(([1, -2, -3, 1, 3, -2, None, -1], -1), True, id="negative-sum"),
        pytest.param(([1, 2, 3], 5), False, id="no-path"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.hasPathSum(tree(args[0]), *args[1:])
    assert actual is expected
