import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([2, 7, 11, 15], 9), [1, 2], id="sample"),
        pytest.param(([-7, -4, -1, 3, 8], -5), [2, 3], id="signed"),
        pytest.param(([1, 2, 2, 6], 4), [2, 3], id="duplicates"),
        pytest.param(([-3, 1, 8, 11], 8), [1, 4], id="boundaries"),
        pytest.param(([-1, 0], -1), [1, 2], id="two-values"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.twoSum(*args)
    assert actual == expected
