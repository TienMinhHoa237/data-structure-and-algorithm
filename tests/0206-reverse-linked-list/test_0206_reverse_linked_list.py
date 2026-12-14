import pytest

from tests.leetcode import linked, values_of


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3, 4, 5],), [5, 4, 3, 2, 1], id="sample"),
        pytest.param(([],), [], id="empty"),
        pytest.param(([1],), [1], id="single"),
        pytest.param(([0, -2, -2, 3],), [3, -2, -2, 0], id="duplicates-and-negative"),
        pytest.param(([1, 2],), [2, 1], id="two"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.reverseList(*(linked(values) for values in args))
    assert values_of(actual) == expected
