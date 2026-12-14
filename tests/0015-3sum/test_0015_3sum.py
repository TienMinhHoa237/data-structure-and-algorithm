import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([-1, 0, 1, 2, -1, -4],), [[-1, -1, 2], [-1, 0, 1]], id="sample"),
        pytest.param(([0, 0, 0, 0],), [[0, 0, 0]], id="all-zeroes"),
        pytest.param(([0, 1, 1],), [], id="absent"),
        pytest.param(([-2, 0, 0, 2, 2],), [[-2, 0, 2]], id="duplicate-pairs"),
        pytest.param(
            ([-4, -2, -2, 0, 1, 1, 2, 3, 4],),
            [[-4, 0, 4], [-4, 1, 3], [-2, -2, 4], [-2, 0, 2], [-2, 1, 1]],
            id="many-solutions",
        ),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.threeSum(*args)
    assert sorted(tuple(sorted(row)) for row in actual) == sorted(tuple(sorted(row)) for row in expected)


def test_seeded(solution):
    from itertools import combinations
    from random import Random

    rng = Random(15)
    for _ in range(60):
        nums = [rng.randint(-5, 5) for _ in range(rng.randrange(3, 15))]
        expected = {tuple(sorted(group)) for group in combinations(nums, 3) if sum(group) == 0}
        assert sorted(tuple(sorted(group)) for group in solution.threeSum(nums)) == sorted(expected), nums
