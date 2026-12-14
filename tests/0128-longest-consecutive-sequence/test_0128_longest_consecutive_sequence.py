import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([100, 4, 200, 1, 3, 2],), 4, id="sample"),
        pytest.param(([],), 0, id="empty"),
        pytest.param(([1, 2, 0, 1],), 3, id="duplicates"),
        pytest.param(([-2, 3, -1, 0, 1, 10],), 4, id="cross-zero"),
        pytest.param(([2, 10, 30],), 1, id="isolated"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.longestConsecutive(*args)
    assert type(actual) is int and actual == expected


def test_large_input(solution):
    assert solution.longestConsecutive(list(range(100_000, 0, -1))) == 100_000
