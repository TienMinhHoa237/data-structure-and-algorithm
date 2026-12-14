import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 8, 6, 2, 5, 4, 8, 3, 7],), 49, id="sample"),
        pytest.param(([1, 1],), 1, id="two"),
        pytest.param(([0, 5, 0],), 0, id="zero-wall"),
        pytest.param(([1, 2, 3, 4, 5],), 6, id="ascending"),
        pytest.param(([4, 4, 4, 4],), 12, id="equal"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.maxArea(*args)
    assert type(actual) is int and actual == expected


def test_seeded(solution):
    from itertools import combinations
    from random import Random

    rng = Random(11)
    for _ in range(50):
        heights = [rng.randrange(15) for _ in range(rng.randrange(2, 30))]
        expected = max((j - i) * min(heights[i], heights[j]) for i, j in combinations(range(len(heights)), 2))
        assert solution.maxArea(heights) == expected, heights
