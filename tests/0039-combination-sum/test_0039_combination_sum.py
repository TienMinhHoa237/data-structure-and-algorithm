import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([2, 3, 6, 7], 7), [[2, 2, 3], [7]], id="sample"),
        pytest.param(([2, 3, 5], 8), [[2, 2, 2, 2], [2, 3, 3], [3, 5]], id="multiple"),
        pytest.param(([2], 1), [], id="absent"),
        pytest.param(([3], 9), [[3, 3, 3]], id="repeated-value"),
        pytest.param(([8, 2, 5], 10), [[8, 2], [2, 2, 2, 2, 2], [5, 5]], id="unsorted-candidates"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.combinationSum(*args)
    assert sorted(tuple(sorted(row)) for row in actual) == sorted(tuple(sorted(row)) for row in expected)
