import pytest

from tests.leetcode import tree


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3], [1, 2, 3]), True, id="same"),
        pytest.param(([1, 2], [1, None, 2]), False, id="different-children"),
        pytest.param(([1, 2, 1], [1, 1, 2]), False, id="same-shape-different-values"),
        pytest.param(([], []), True, id="both-empty"),
        pytest.param(([], [0]), False, id="one-empty"),
        pytest.param(([0, -1, 2, 3], [0, -1, 2, 4]), False, id="late-difference"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.isSameTree(*(tree(values) for values in args))
    assert actual is expected
