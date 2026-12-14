import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([-1, 0, 3, 5, 9, 12], 9), 4, id="sample"),
        pytest.param(([-1, 0, 3, 5, 9, 12], 2), -1, id="missing-middle"),
        pytest.param(([-9, -2, 0], -9), 0, id="first"),
        pytest.param(([1, 3, 5], 5), 2, id="last"),
        pytest.param(([5], -1), -1, id="singleton-miss"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.search(*args)
    assert type(actual) is int and actual == expected
