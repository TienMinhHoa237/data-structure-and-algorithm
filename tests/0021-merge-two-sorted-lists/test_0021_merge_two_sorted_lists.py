import pytest

from tests.leetcode import linked, values_of


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 4], [1, 3, 4]), [1, 1, 2, 3, 4, 4], id="sample"),
        pytest.param(([], []), [], id="both-empty"),
        pytest.param(([], [0]), [0], id="first-empty"),
        pytest.param(([-1, 2], []), [-1, 2], id="second-empty"),
        pytest.param(([-3, -3, 5], [-3, -2, 1]), [-3, -3, -3, -2, 1, 5], id="negative-and-repeats"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.mergeTwoLists(*(linked(values) for values in args))
    assert values_of(actual) == expected
