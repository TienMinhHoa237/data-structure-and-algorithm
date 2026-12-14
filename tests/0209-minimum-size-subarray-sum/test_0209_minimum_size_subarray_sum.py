import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((7, [2, 3, 1, 2, 4, 3]), 2, id="sample"),
        pytest.param((4, [1, 4, 4]), 1, id="single-enough"),
        pytest.param((11, [1, 1, 1, 1]), 0, id="absent"),
        pytest.param((5, [2, 3]), 2, id="whole-array"),
        pytest.param((11, [1, 2, 3, 4, 5]), 3, id="shrink-multiple-times"),
        pytest.param((3, [4]), 1, id="surplus"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.minSubArrayLen(*args)
    assert type(actual) is int and actual == expected
