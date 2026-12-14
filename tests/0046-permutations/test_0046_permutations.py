import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            ([1, 2, 3],),
            [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]],
            id="sample",
        ),
        pytest.param(([0, 1],), [[0, 1], [1, 0]], id="two"),
        pytest.param(([-1],), [[-1]], id="single"),
        pytest.param(
            ([2, -1, 0],),
            [[2, -1, 0], [2, 0, -1], [-1, 2, 0], [-1, 0, 2], [0, -1, 2], [0, 2, -1]],
            id="signed",
        ),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.permute(*args)
    assert sorted(map(tuple, actual)) == sorted(map(tuple, expected))


def test_all_permutations_at_limit(solution):
    from itertools import permutations

    nums = list(range(6))
    assert sorted(map(tuple, solution.permute(nums))) == sorted(permutations(nums))
