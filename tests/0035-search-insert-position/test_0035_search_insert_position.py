import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 3, 5, 6], 5), 2, id="present"),
        pytest.param(([1, 3, 5, 6], 2), 1, id="middle"),
        pytest.param(([1, 3, 5, 6], 7), 4, id="after-last"),
        pytest.param(([1, 3, 5, 6], 0), 0, id="before-first"),
        pytest.param(([-3], -3), 0, id="singleton"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.searchInsert(*args)
    assert type(actual) is int and actual == expected
