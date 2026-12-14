import pytest

from tests.leetcode import tree


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([3, 1, 4, None, 2], 1), 1, id="sample"),
        pytest.param(([5, 3, 6, 2, 4, None, None, 1], 3), 3, id="inner-value"),
        pytest.param(([2, 1, 5, None, None, 3, 7], 5), 7, id="last"),
        pytest.param(([0], 1), 0, id="single"),
        pytest.param(([5, 4, None, 3, None, 2], 2), 3, id="skewed"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.kthSmallest(tree(args[0]), *args[1:])
    assert actual == expected
