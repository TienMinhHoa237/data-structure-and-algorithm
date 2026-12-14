import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((4,), 2, id="perfect-square"),
        pytest.param((8,), 2, id="non-square"),
        pytest.param((0,), 0, id="zero"),
        pytest.param((1,), 1, id="one"),
        pytest.param((2147395599,), 46339, id="just-below-square"),
        pytest.param((2147483647,), 46340, id="upper-bound"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.mySqrt(*args)
    assert type(actual) is int and actual == expected


def test_seeded(solution):
    from math import isqrt
    from random import Random

    rng = Random(69)
    for _ in range(100):
        number = rng.randrange(2**31)
        assert solution.mySqrt(number) == isqrt(number), number
