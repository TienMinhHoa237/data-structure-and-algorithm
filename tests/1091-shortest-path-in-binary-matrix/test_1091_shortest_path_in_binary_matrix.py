import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[0, 1], [1, 0]],), 2, id="diagonal-allowed"),
        pytest.param(([[0, 0, 0], [1, 1, 0], [1, 1, 0]],), 4, id="sample"),
        pytest.param(([[1, 0], [0, 0]],), -1, id="blocked-start"),
        pytest.param(([[0, 0], [0, 1]],), -1, id="blocked-end"),
        pytest.param(([[0]],), 1, id="one-open-cell"),
        pytest.param(([[1]],), -1, id="one-blocked-cell"),
        pytest.param(([[0, 1, 1], [1, 1, 1], [1, 1, 0]],), -1, id="disconnected"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.shortestPathBinaryMatrix(*args)
    assert type(actual) is int and actual == expected
