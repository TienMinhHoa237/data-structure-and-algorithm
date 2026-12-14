import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 5, 11, 5],), True, id="sample"),
        pytest.param(([1, 2, 3, 5],), False, id="odd-total"),
        pytest.param(([2],), False, id="single"),
        pytest.param(([2, 3, 7],), False, id="use-each-once"),
        pytest.param(([2, 2, 3, 5],), False, id="duplicate-values"),
        pytest.param(([2, 2, 2, 2],), True, id="many-occurrences"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.canPartition(*args)
    assert actual is expected


def test_seeded_against_subsets(solution):
    from itertools import combinations
    from random import Random

    rng = Random(416)
    for _ in range(50):
        nums = [rng.randint(1, 15) for _ in range(rng.randint(1, 10))]
        total = sum(nums)
        expected = any(2 * sum(group) == total for count in range(len(nums) + 1)
                       for group in combinations(nums, count))
        assert solution.canPartition(nums) is expected, nums
