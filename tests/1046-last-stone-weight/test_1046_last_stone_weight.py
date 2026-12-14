import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([2, 7, 4, 1, 8, 1],), 1, id="sample"),
        pytest.param(([7],), 7, id="single"),
        pytest.param(([5, 5],), 0, id="all-destroyed"),
        pytest.param(([1, 3, 3, 5, 8],), 2, id="largest-first-matters"),
        pytest.param(([10, 4, 2],), 4, id="difference-returns"),
        pytest.param(([8, 8, 8, 8],), 0, id="even-count"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.lastStoneWeight(*args)
    assert type(actual) is int and actual == expected
