import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((0,), [0], id="zero"),
        pytest.param((2,), [0, 1, 1], id="two"),
        pytest.param((5,), [0, 1, 1, 2, 1, 2], id="five"),
        pytest.param((8,), [0, 1, 1, 2, 1, 2, 2, 3, 1], id="power-of-two-boundary"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.countBits(*args)
    assert actual == expected


def test_large_input(solution):
    assert solution.countBits(100_000) == [i.bit_count() for i in range(100_001)]
