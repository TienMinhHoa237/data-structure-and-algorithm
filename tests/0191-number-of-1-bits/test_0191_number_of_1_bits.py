import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((11,), 3, id="sample"),
        pytest.param((128,), 1, id="single-high-bit"),
        pytest.param((2147483645,), 30, id="mixed"),
        pytest.param((1,), 1, id="one"),
        pytest.param((1431655765,), 16, id="alternating"),
        pytest.param((2147483647,), 31, id="all-low-31-bits"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.hammingWeight(*args)
    assert type(actual) is int and actual == expected


def test_seeded(solution):
    from random import Random

    rng = Random(191)
    for _ in range(80):
        number = rng.randint(1, 2**31 - 1)
        assert solution.hammingWeight(number) == bin(number).count("1"), number
