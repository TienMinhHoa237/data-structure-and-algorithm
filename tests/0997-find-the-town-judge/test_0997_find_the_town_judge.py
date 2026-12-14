import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((2, [[1, 2]]), 2, id="sample"),
        pytest.param((3, [[1, 3], [2, 3]]), 3, id="three"),
        pytest.param((3, [[1, 3], [2, 3], [3, 1]]), -1, id="knows-someone"),
        pytest.param((1, []), 1, id="single"),
        pytest.param((4, []), -1, id="no-edges"),
        pytest.param((4, [[1, 3], [2, 3]]), -1, id="not-enough-trust"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.findJudge(*args)
    assert type(actual) is int and actual == expected
