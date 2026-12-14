from collections import defaultdict
from itertools import combinations
from random import Random

import pytest


def check_pair(solution, nums, target, expected):
    result = solution.twoSum(nums.copy(), target)
    assert isinstance(result, list) and len(result) == 2
    assert all(type(index) is int and 0 <= index < len(nums) for index in result)
    assert sorted(result) == expected, (nums, target)


@pytest.mark.parametrize(
    ("nums", "target", "expected"),
    [
        pytest.param([2, 7, 11, 15], 9, [0, 1], id="sample"),
        pytest.param([3, 2, 4], 6, [1, 2], id="sample-unsorted"),
        pytest.param([3, 3], 6, [0, 1], id="sample-duplicates"),
        pytest.param([-6, -2, 0, 8], -8, [0, 1], id="negative-target"),
        pytest.param([0, 3, 4, 0], 0, [0, 3], id="two-zeroes"),
        pytest.param([-(10**9), 10**9], 0, [0, 1], id="value-bounds"),
    ],
)
def test_examples_and_edges(solution, nums, target, expected):
    check_pair(solution, nums, target, expected)


def test_seeded_against_brute_force(solution):
    rng = Random(2026)
    for _ in range(80):
        nums = rng.sample(range(-100, 101), 12)
        sums = defaultdict(list)
        for i, j in combinations(range(len(nums)), 2):
            sums[nums[i] + nums[j]].append([i, j])
        unique_targets = [target for target, pairs in sums.items() if len(pairs) == 1]
        target = rng.choice(unique_targets)
        check_pair(solution, nums, target, sums[target][0])


def test_maximum_length(solution):
    nums = list(range(10_000))
    check_pair(solution, nums, 19_997, [9998, 9999])
