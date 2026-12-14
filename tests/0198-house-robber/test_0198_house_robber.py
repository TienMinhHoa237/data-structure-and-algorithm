import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 3, 1],), 4, id="sample"),
        pytest.param(([2, 7, 9, 3, 1],), 12, id="mixed"),
        pytest.param(([9],), 9, id="single"),
        pytest.param(([0, 0, 0],), 0, id="zeroes"),
        pytest.param(([2, 1, 1, 2],), 4, id="skip-neighbor"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.rob(*args)
    assert type(actual) is int and actual == expected


def test_seeded_against_subsets(solution):
    from random import Random

    rng = Random(198)
    for _ in range(50):
        nums = [rng.randrange(25) for _ in range(rng.randrange(1, 11))]
        expected = max(sum(value for i, value in enumerate(nums) if mask >> i & 1)
                       for mask in range(1 << len(nums)) if not (mask & (mask << 1)))
        assert solution.rob(nums) == expected, nums
