import pytest

from tests.leetcode import tree


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([3, 9, 20, None, None, 15, 7],), 3, id="sample"),
        pytest.param(([],), 0, id="empty"),
        pytest.param(([0],), 1, id="single"),
        pytest.param(([1, None, 2, None, 3, None, 4],), 4, id="right-chain"),
        pytest.param(([1, 2, 3, 4, None, None, None, 5],), 4, id="sparse"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.maxDepth(*(tree(values) for values in args))
    assert actual == expected
