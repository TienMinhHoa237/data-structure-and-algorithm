import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]],), 20, id="sample"),
        pytest.param(([[3, 12], [-2, 5], [-4, 1]],), 18, id="signed"),
        pytest.param(([[0, 0]],), 0, id="single"),
        pytest.param(([[0, 0], [0, 1], [1, 0], [1, 1]],), 3, id="square"),
        pytest.param(([[-4, 0], [10, 0], [2, 0], [-1, 0]],), 14, id="collinear"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.minCostConnectPoints(*args)
    assert type(actual) is int and actual == expected


def test_seeded_against_kruskal(solution):
    from itertools import combinations
    from random import Random

    rng = Random(1584)
    population = [(x, y) for x in range(-5, 6) for y in range(-5, 6)]
    for _ in range(35):
        points = [list(point) for point in rng.sample(population, rng.randint(2, 9))]
        edges = sorted((abs(points[a][0] - points[b][0]) + abs(points[a][1] - points[b][1]), a, b)
                       for a, b in combinations(range(len(points)), 2))
        groups = list(range(len(points)))
        expected = 0
        for cost, a, b in edges:
            if groups[a] != groups[b]:
                old, new = groups[b], groups[a]
                groups = [new if value == old else value for value in groups]
                expected += cost
        assert solution.minCostConnectPoints(points) == expected, points
