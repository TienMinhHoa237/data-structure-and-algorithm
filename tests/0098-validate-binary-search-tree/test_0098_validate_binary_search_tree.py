import pytest

from tests.leetcode import tree


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([2, 1, 3],), True, id="sample"),
        pytest.param(([5, 1, 4, None, None, 3, 6],), False, id="subtree-violates-root"),
        pytest.param(([2, 2, 3],), False, id="duplicate"),
        pytest.param(([0, -2147483648, 2147483647],), True, id="extreme-values"),
        pytest.param(([10, 5, 15, None, 11],), False, id="deep-left-violation"),
        pytest.param(([-8],), True, id="single"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.isValidBST(*(tree(values) for values in args))
    assert actual is expected
