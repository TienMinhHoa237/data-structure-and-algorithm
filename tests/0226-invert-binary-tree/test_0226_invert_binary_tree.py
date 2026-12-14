import pytest

from tests.leetcode import tree, tree_values


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([4, 2, 7, 1, 3, 6, 9],), [4, 7, 2, 9, 6, 3, 1], id="sample"),
        pytest.param(([],), [], id="empty"),
        pytest.param(([5],), [5], id="single"),
        pytest.param(([1, 2, None, 3],), [1, None, 2, None, 3], id="one-sided"),
        pytest.param(([1, 2, 3, None, 4],), [1, 3, 2, None, None, 4], id="sparse"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.invertTree(tree(args[0]))
    assert tree_values(actual) == expected
