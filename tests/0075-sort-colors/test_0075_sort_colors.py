import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([2, 0, 2, 1, 1, 0],), [0, 0, 1, 1, 2, 2], id="sample"),
        pytest.param(([2, 0, 0, 2],), [0, 0, 2, 2], id="only-red-blue"),
        pytest.param(([1],), [1], id="singleton"),
        pytest.param(([2, 1, 0],), [0, 1, 2], id="reversed"),
        pytest.param(([2, 2, 2],), [2, 2, 2], id="uniform"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    solution.sortColors(*args)
    assert args[0] == expected
