import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((3, 7), 28, id="sample"),
        pytest.param((3, 2), 3, id="rectangular"),
        pytest.param((1, 1), 1, id="single"),
        pytest.param((1, 100), 1, id="one-row"),
        pytest.param((7, 3), 28, id="swapped"),
        pytest.param((13, 13), 2704156, id="large-within-result-bound"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.uniquePaths(*args)
    assert type(actual) is int and actual == expected
