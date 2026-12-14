import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[1, 1, 0, 0], [0, 1, 0, 1], [1, 0, 0, 1]],), 3, id="mixed"),
        pytest.param(([[0, 0]],), 0, id="all-water"),
        pytest.param(([[1]],), 1, id="single"),
        pytest.param(([[1, 0], [0, 1]],), 1, id="diagonal"),
        pytest.param(([[1, 0, 1, 1], [0, 0, 1, 1], [0, 0, 0, 1]],), 5, id="larger-later"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.maxAreaOfIsland(*args)
    assert type(actual) is int and actual == expected
