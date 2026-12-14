import pytest

from tests.leetcode import tree


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, None, 2, 3],), [1, 3, 2], id="sample"),
        pytest.param(([],), [], id="empty"),
        pytest.param(([1],), [1], id="single"),
        pytest.param(([3, 2, None, 1],), [1, 2, 3], id="left-chain"),
        pytest.param(([2, 5, 1, 5, None, 7],), [5, 5, 2, 7, 1], id="not-a-bst"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.inorderTraversal(*(tree(values) for values in args))
    assert actual == expected
