import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 1, 2],), [1, 2], id="sample"),
        pytest.param(([0, 0, 1, 1, 1, 2, 2, 3, 3, 4],), [0, 1, 2, 3, 4], id="mixed"),
        pytest.param(([-3, -3, -3],), [-3], id="all-equal"),
        pytest.param(([-1, 0, 5],), [-1, 0, 5], id="all-unique"),
        pytest.param(([42],), [42], id="single"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    length = solution.removeDuplicates(*args)
    assert length == len(expected)
    assert args[0][:length] == expected
