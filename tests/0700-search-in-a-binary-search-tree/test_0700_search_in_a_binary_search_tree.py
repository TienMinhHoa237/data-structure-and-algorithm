import pytest

from tests.leetcode import tree, tree_values


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([4, 2, 7, 1, 3], 2), [2, 1, 3], id="sample"),
        pytest.param(([4, 2, 7, 1, 3], 5), [], id="missing"),
        pytest.param(([4, 2, 7, 1, 3], 4), [4, 2, 7, 1, 3], id="root-match"),
        pytest.param(([8, 3, 10, 1, 6], 6), [6], id="leaf"),
        pytest.param(([8, 3, 10, None, None, 9, 14], 10), [10, 9, 14], id="right-subtree"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.searchBST(tree(args[0]), *args[1:])
    assert tree_values(actual) == expected
