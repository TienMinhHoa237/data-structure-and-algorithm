import pytest

from tests.leetcode import linked, values_of


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[1, 4, 5], [1, 3, 4], [2, 6]],), [1, 1, 2, 3, 4, 4, 5, 6], id="sample"),
        pytest.param(([],), [], id="no-lists"),
        pytest.param(([[], []],), [], id="all-empty"),
        pytest.param(([[], [-3, 4], [], [-3, 0, 7]],), [-3, -3, 0, 4, 7], id="sparse"),
        pytest.param(([[1, 1, 1]],), [1, 1, 1], id="single-list"),
        pytest.param(([[7], [-8], [1], [7]],), [-8, 1, 7, 7], id="many-singletons"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.mergeKLists([linked(values) for values in args[0]])
    assert values_of(actual) == expected
