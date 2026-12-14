import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((5, [1, 2, 5]), 4, id="sample"),
        pytest.param((3, [2]), 0, id="impossible"),
        pytest.param((10, [10]), 1, id="single-coin"),
        pytest.param((0, [2, 5]), 1, id="zero"),
        pytest.param((4, [1, 2]), 3, id="permutations-are-not-distinct"),
        pytest.param((5, [3, 1, 2]), 5, id="unsorted"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.change(*args)
    assert type(actual) is int and actual == expected
