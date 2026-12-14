import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[1, 2], [2, 3], [3, 4], [1, 3]],), 1, id="sample"),
        pytest.param(([[1, 2], [1, 2], [1, 2]],), 2, id="all-equal"),
        pytest.param(([[1, 2], [2, 3]],), 0, id="touching"),
        pytest.param(([[4, 5], [0, 10], [1, 2], [3, 4]],), 1, id="contained-and-unsorted"),
        pytest.param(([[-8, -5], [-6, -4], [-4, -1]],), 1, id="negative"),
        pytest.param(([[1, 2]],), 0, id="single"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.eraseOverlapIntervals(*args)
    assert type(actual) is int and actual == expected
