import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 7, 3, 6, 5, 6],), 3, id="sample"),
        pytest.param(([2, 1, -1],), 0, id="left-boundary"),
        pytest.param(([-1, 1, 0],), 2, id="right-boundary"),
        pytest.param(([0, 0, 0],), 0, id="first-of-many"),
        pytest.param(([1, 2, 3],), -1, id="absent"),
        pytest.param(([5],), 0, id="single"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.pivotIndex(*args)
    assert type(actual) is int and actual == expected


def test_seeded(solution):
    from random import Random

    rng = Random(724)
    for _ in range(80):
        nums = [rng.randint(-5, 5) for _ in range(rng.randint(1, 25))]
        expected = next((i for i in range(len(nums)) if sum(nums[:i]) == sum(nums[i + 1:])), -1)
        assert solution.pivotIndex(nums) == expected, nums
