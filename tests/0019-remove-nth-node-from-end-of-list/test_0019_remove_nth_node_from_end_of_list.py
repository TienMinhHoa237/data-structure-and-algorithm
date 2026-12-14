import pytest

from tests.leetcode import linked, values_of


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3, 4, 5], 2), [1, 2, 3, 5], id="sample"),
        pytest.param(([1], 1), [], id="delete-only-node"),
        pytest.param(([5, 7], 2), [7], id="delete-head"),
        pytest.param(([1, 2], 1), [1], id="delete-tail"),
        pytest.param(([8, 8, -1, 8], 3), [8, -1, 8], id="delete-among-duplicates"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.removeNthFromEnd(linked(args[0]), *args[1:])
    assert values_of(actual) == expected
