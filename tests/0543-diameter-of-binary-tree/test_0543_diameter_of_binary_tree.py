import pytest

from tests.leetcode import tree


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3, 4, 5],), 3, id="sample"),
        pytest.param(([1],), 0, id="single"),
        pytest.param(([1, 2],), 1, id="two"),
        pytest.param(([1, 2, None, 3, 4, 5, None, None, 6],), 4, id="diameter-below-root"),
        pytest.param(([1, None, 2, None, 3, None, 4],), 3, id="long-chain"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.diameterOfBinaryTree(*(tree(values) for values in args))
    assert actual == expected
