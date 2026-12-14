import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 1, 1], 2), 2, id="sample"),
        pytest.param(([1, 2, 3], 3), 2, id="overlapping"),
        pytest.param(([0, 0, 0], 0), 6, id="zeroes"),
        pytest.param(([1, -1, 1, -1], 0), 4, id="signed-cancellation"),
        pytest.param(([-1, -1, 1], -1), 3, id="negative-target"),
        pytest.param(([2], 1), 0, id="no-match"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.subarraySum(*args)
    assert type(actual) is int and actual == expected


def test_seeded(solution):
    from random import Random

    rng = Random(560)
    for _ in range(80):
        nums = [rng.randint(-4, 4) for _ in range(rng.randint(1, 18))]
        target = rng.randint(-8, 8)
        expected = sum(sum(nums[i:j]) == target for i in range(len(nums)) for j in range(i + 1, len(nums) + 1))
        assert solution.subarraySum(nums, target) == expected, (nums, target)


def test_large_input(solution):
    assert solution.subarraySum([0] * 20_000, 0) == 200_010_000
