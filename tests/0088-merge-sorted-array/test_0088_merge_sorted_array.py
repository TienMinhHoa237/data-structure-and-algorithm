import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3), [1, 2, 2, 3, 5, 6], id="sample"),
        pytest.param(([1], 1, [], 0), [1], id="second-empty"),
        pytest.param(([0], 0, [1], 1), [1], id="first-empty"),
        pytest.param(([4, 5, 0, 0], 2, [1, 2], 2), [1, 2, 4, 5], id="second-precedes-first"),
        pytest.param(([-2, 0, 0, 0], 2, [-1, 0], 2), [-2, -1, 0, 0], id="zero-as-data"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    solution.merge(*args)
    assert args[0] == expected
