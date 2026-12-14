import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([2, 2, 1],), 1, id="sample"),
        pytest.param(([4, 1, 2, 1, 2],), 4, id="mixed"),
        pytest.param(([1],), 1, id="single"),
        pytest.param(([-3, -3, -9],), -9, id="negative"),
        pytest.param(([-2, 4, -2, 4, 0],), 0, id="zero"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.singleNumber(*args)
    assert type(actual) is int and actual == expected
