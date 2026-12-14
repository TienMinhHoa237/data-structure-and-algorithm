import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([3, 2, 1, 5, 6, 4], 2), 5, id="sample"),
        pytest.param(([3, 2, 3, 1, 2, 4, 5, 5, 6], 4), 4, id="duplicates-count"),
        pytest.param(([-8], 1), -8, id="singleton"),
        pytest.param(([-7, -2, -9], 1), -2, id="first"),
        pytest.param(([0, -1, 3], 3), -1, id="last"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.findKthLargest(*args)
    assert type(actual) is int and actual == expected


def test_large_input(solution):
    assert solution.findKthLargest([7] * 50_000 + list(range(50_000)), 2) == 49_998
