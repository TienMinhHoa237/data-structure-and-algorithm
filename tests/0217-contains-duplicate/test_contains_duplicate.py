from random import Random

import pytest


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        pytest.param([1, 2, 3, 1], True, id="sample-duplicate"),
        pytest.param([1, 2, 3, 4], False, id="sample-distinct"),
        pytest.param([1, 1, 1, 3, 3, 4, 3, 2, 2, 4, 2], True, id="sample-many-duplicates"),
        pytest.param([0], False, id="single-value"),
        pytest.param([0, -4, 8, -4], True, id="negative-duplicate"),
        pytest.param([-(10**9), 10**9], False, id="value-bounds"),
    ],
)
def test_examples_and_edges(solution, nums, expected):
    assert solution.containsDuplicate(nums.copy()) is expected


def test_seeded_against_sorted_neighbors(solution):
    rng = Random(2026)
    for _ in range(40):
        nums = rng.sample(range(-100, 101), rng.randint(1, 20))
        expected = rng.choice([True, False])
        if expected:
            nums.append(rng.choice(nums))
        rng.shuffle(nums)
        ordered = sorted(nums)
        duplicate = any(left == right for left, right in zip(ordered, ordered[1:]))
        assert solution.containsDuplicate(nums.copy()) is duplicate, nums


def test_maximum_length(solution):
    assert solution.containsDuplicate(list(range(100_000))) is False
