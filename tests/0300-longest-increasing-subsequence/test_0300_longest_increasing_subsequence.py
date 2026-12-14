import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([10, 9, 2, 5, 3, 7, 101, 18],), 4, id="sample"),
        pytest.param(([0, 1, 0, 3, 2, 3],), 4, id="nonconsecutive"),
        pytest.param(([7, 7, 7, 7],), 1, id="duplicates-are-not-increasing"),
        pytest.param(([4, 3, 2, 1],), 1, id="decreasing"),
        pytest.param(([-5, -2, -3, -1, 0],), 4, id="signed"),
        pytest.param(([5],), 1, id="single"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.lengthOfLIS(*args)
    assert type(actual) is int and actual == expected


def test_seeded_against_subsequences(solution):
    from itertools import combinations
    from random import Random

    rng = Random(300)
    for _ in range(40):
        nums = [rng.randrange(-5, 6) for _ in range(rng.randrange(1, 10))]
        expected = max(size for size in range(1, len(nums) + 1)
                       if any(all(a < b for a, b in zip(group, group[1:]))
                              for group in combinations(nums, size)))
        assert solution.lengthOfLIS(nums) == expected, nums
