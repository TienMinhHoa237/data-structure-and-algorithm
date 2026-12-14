import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([73, 74, 75, 71, 69, 72, 76, 73],), [1, 1, 4, 2, 1, 1, 0, 0], id="sample"),
        pytest.param(([70, 70, 70, 71],), [3, 2, 1, 0], id="equal-is-not-warmer"),
        pytest.param(([90, 80, 70],), [0, 0, 0], id="descending"),
        pytest.param(([30],), [0], id="singleton"),
        pytest.param(([30, 32, 31, 40],), [1, 2, 1, 0], id="warmer-not-hottest"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.dailyTemperatures(*args)
    assert actual == expected


def test_large_input(solution):
    assert solution.dailyTemperatures([70] * 99_999 + [71]) == list(range(99_999, -1, -1))
