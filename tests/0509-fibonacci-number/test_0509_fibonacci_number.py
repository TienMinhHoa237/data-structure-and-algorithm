import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((0,), 0, id="zero"),
        pytest.param((1,), 1, id="one"),
        pytest.param((2,), 1, id="two"),
        pytest.param((4,), 3, id="sample"),
        pytest.param((10,), 55, id="larger"),
        pytest.param((30,), 832040, id="upper-bound"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.fib(*args)
    assert type(actual) is int and actual == expected
