import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3], [1, 1]), 1, id="sample"),
        pytest.param(([1, 2], [1, 2, 3]), 2, id="enough"),
        pytest.param(([1], []), 0, id="no-cookies"),
        pytest.param(([10, 9, 8, 7], [5, 6, 7, 8]), 2, id="sort-both"),
        pytest.param(([2, 2, 2], [1, 2, 2, 3]), 3, id="duplicates"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.findContentChildren(*args)
    assert type(actual) is int and actual == expected
