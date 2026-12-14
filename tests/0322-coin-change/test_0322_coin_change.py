import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 2, 5], 11), 3, id="sample"),
        pytest.param(([2], 3), -1, id="impossible"),
        pytest.param(([1], 0), 0, id="zero"),
        pytest.param(([1, 3, 4], 6), 2, id="greedy-fails"),
        pytest.param(([5, 2, 3], 7), 2, id="unsorted"),
        pytest.param(([1, 2147483647], 2), 2, id="large-denomination"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.coinChange(*args)
    assert type(actual) is int and actual == expected


def test_seeded_against_breadth_first_search(solution):
    from collections import deque
    from random import Random

    rng = Random(322)
    for _ in range(60):
        coins = rng.sample(range(1, 13), rng.randrange(1, 6))
        amount = rng.randrange(40)
        queue = deque([(0, 0)])
        reached = {0}
        expected = -1
        while queue:
            value, steps = queue.popleft()
            if value == amount:
                expected = steps
                break
            for coin in coins:
                candidate = value + coin
                if candidate <= amount and candidate not in reached:
                    reached.add(candidate)
                    queue.append((candidate, steps + 1))
        assert solution.coinChange(coins, amount) == expected, (coins, amount)
