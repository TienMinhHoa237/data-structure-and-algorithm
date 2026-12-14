import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[2, 1, 1], [1, 1, 0], [0, 1, 1]],), 4, id="sample"),
        pytest.param(([[2, 1, 1], [0, 1, 1], [1, 0, 1]],), -1, id="unreachable"),
        pytest.param(([[0, 2]],), 0, id="no-fresh"),
        pytest.param(([[1]],), -1, id="no-rotten"),
        pytest.param(([[0]],), 0, id="no-oranges"),
        pytest.param(([[2, 1, 1, 1, 2]],), 2, id="simultaneous-sources"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.orangesRotting(*args)
    assert type(actual) is int and actual == expected
