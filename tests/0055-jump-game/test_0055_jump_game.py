import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([2, 3, 1, 1, 4],), True, id="sample"),
        pytest.param(([3, 2, 1, 0, 4],), False, id="blocked"),
        pytest.param(([0],), True, id="single-zero"),
        pytest.param(([0, 1],), False, id="zero-start"),
        pytest.param(([2, 0, 0],), True, id="jump-over-zeroes"),
        pytest.param(([2, 4, 0, 0, 0, 1],), True, id="must-jump-shorter-first"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.canJump(*args)
    assert actual is expected


def test_seeded_against_reachable_indices(solution):
    from random import Random

    rng = Random(55)
    for _ in range(65):
        nums = [rng.randrange(6) for _ in range(rng.randint(1, 22))]
        reachable = {0}
        for index, distance in enumerate(nums):
            if index in reachable:
                reachable.update(range(index + 1, min(len(nums), index + distance + 1)))
        assert solution.canJump(nums) is (len(nums) - 1 in reachable), nums
