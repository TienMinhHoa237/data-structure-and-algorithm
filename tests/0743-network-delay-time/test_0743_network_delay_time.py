import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[2, 1, 1], [2, 3, 1], [3, 4, 1]], 4, 2), 2, id="sample"),
        pytest.param(([[1, 2, 1]], 2, 2), -1, id="direction-matters"),
        pytest.param(([[1, 2, 20], [1, 3, 2], [3, 2, 3]], 3, 1), 5, id="shorter-indirect"),
        pytest.param(([[1, 2, 0], [2, 3, 0]], 3, 1), 0, id="zero-weights"),
        pytest.param(([[1, 2, 2]], 3, 1), -1, id="unreached-vertex"),
        pytest.param(([[1, 2, 2], [2, 1, 1], [2, 3, 8], [1, 3, 5]], 3, 1), 5, id="weighted-cycle"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.networkDelayTime(*args)
    assert type(actual) is int and actual == expected


def test_seeded_against_edge_relaxation(solution):
    from math import inf
    from random import Random

    rng = Random(743)
    for _ in range(50):
        n = rng.randint(2, 8)
        edges = [[a, b, rng.randrange(20)] for a in range(1, n + 1)
                 for b in range(1, n + 1) if a != b and rng.random() < 0.4]
        if not edges:
            edges = [[1, 2, 0]]
        source = rng.randint(1, n)
        dist = [inf] * n
        dist[source - 1] = 0
        for _ in range(n - 1):
            for a, b, weight in edges:
                dist[b - 1] = min(dist[b - 1], dist[a - 1] + weight)
        expected = -1 if inf in dist else max(dist)
        assert solution.networkDelayTime(edges, n, source) == expected, (edges, source)
