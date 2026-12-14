import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([3, 6, 7, 11], 8), 4, id="sample"),
        pytest.param(([30, 11, 23, 4, 20], 5), 30, id="no-extra-time"),
        pytest.param(([30, 11, 23, 4, 20], 6), 23, id="one-extra-hour"),
        pytest.param(([9], 3), 3, id="one-pile"),
        pytest.param(([1, 1, 1], 10), 1, id="minimum-speed"),
        pytest.param(([1000000000, 1000000000, 1000000000], 1000000000), 4, id="large-sum"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.minEatingSpeed(*args)
    assert type(actual) is int and actual == expected


def test_seeded(solution):
    from random import Random

    rng = Random(875)
    for _ in range(65):
        piles = [rng.randrange(1, 35) for _ in range(rng.randrange(1, 9))]
        hours = rng.randrange(len(piles), sum(piles) + 1)
        expected = next(k for k in range(1, max(piles) + 1)
                        if sum((p + k - 1) // k for p in piles) <= hours)
        assert solution.minEatingSpeed(piles, hours) == expected, (piles, hours)
