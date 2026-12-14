import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([4, 1, 2], [1, 3, 4, 2]), [-1, 3, -1], id="sample"),
        pytest.param(([2, 4], [1, 2, 3, 4]), [3, -1], id="ascending"),
        pytest.param(([2, 1, 3], [2, 1, 3, 5]), [3, 3, 5], id="not-largest-to-right"),
        pytest.param(([2, 1, 3], [3, 2, 1]), [-1, -1, -1], id="descending"),
        pytest.param(([0], [0]), [-1], id="singleton"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.nextGreaterElement(*args)
    assert actual == expected
