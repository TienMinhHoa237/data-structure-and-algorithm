import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([-2, 1, -3, 4, -1, 2, 1, -5, 4],), 6, id="sample"),
        pytest.param(([-1],), -1, id="single-negative"),
        pytest.param(([-3, -2, -5],), -2, id="all-negative"),
        pytest.param(([5, 4, 1, 7, 8],), 25, id="all-positive"),
        pytest.param(([4, -1, 4],), 7, id="do-not-reset-on-negative-value"),
        pytest.param(([-2, 0, -1],), 0, id="zero-is-legal"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.maxSubArray(*args)
    assert type(actual) is int and actual == expected


def test_seeded_against_all_subarrays(solution):
    from random import Random

    rng = Random(53)
    for _ in range(70):
        nums = [rng.randint(-30, 30) for _ in range(rng.randint(1, 18))]
        expected = max(sum(nums[i:j]) for i in range(len(nums)) for j in range(i + 1, len(nums) + 1))
        assert solution.maxSubArray(nums) == expected, nums
