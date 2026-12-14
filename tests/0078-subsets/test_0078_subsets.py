import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            ([1, 2, 3],),
            [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]],
            id="sample",
        ),
        pytest.param(([0],), [[], [0]], id="single"),
        pytest.param(([-1, 2],), [[], [-1], [2], [-1, 2]], id="signed"),
        pytest.param(
            ([9, -2, 0],),
            [[], [9], [-2], [0], [9, -2], [9, 0], [-2, 0], [9, -2, 0]],
            id="input-order-independent",
        ),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.subsets(*args)
    assert sorted(tuple(sorted(row)) for row in actual) == sorted(tuple(sorted(row)) for row in expected)


def test_all_subsets_at_limit(solution):
    from itertools import combinations

    nums = list(range(10))
    expected = [subset for size in range(len(nums) + 1) for subset in combinations(nums, size)]
    assert sorted(tuple(sorted(group)) for group in solution.subsets(nums)) == sorted(expected)
