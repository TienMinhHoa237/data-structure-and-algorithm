import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([5, 2, 3, 1],), [1, 2, 3, 5], id="sample"),
        pytest.param(([5, 1, 1, 2, 0, 0],), [0, 0, 1, 1, 2, 5], id="sample-duplicates"),
        pytest.param(([50000, -50000, 0, 2, -2],), [-50000, -2, 0, 2, 50000], id="signed-bounds"),
        pytest.param(([7],), [7], id="singleton"),
        pytest.param(([1, 1, 1, 1],), [1, 1, 1, 1], id="equal"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.sortArray(*args)
    assert actual == expected


def test_large_and_presorted(solution):
    from random import Random

    rng = Random(912)
    random_values = [rng.randint(-50_000, 50_000) for _ in range(50_000)]
    for nums in (random_values, list(range(50_000)), [7] * 50_000):
        expected = sorted(nums)
        assert solution.sortArray(nums) == expected
