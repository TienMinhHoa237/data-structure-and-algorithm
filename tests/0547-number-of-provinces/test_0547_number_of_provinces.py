import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[1, 1, 0], [1, 1, 0], [0, 0, 1]],), 2, id="sample"),
        pytest.param(([[1, 0, 0], [0, 1, 0], [0, 0, 1]],), 3, id="isolated"),
        pytest.param(([[1, 1, 0], [1, 1, 1], [0, 1, 1]],), 1, id="transitive"),
        pytest.param(([[1]],), 1, id="single"),
        pytest.param(
            ([[1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1]],),
            2,
            id="interleaved-components",
        ),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.findCircleNum(*args)
    assert type(actual) is int and actual == expected
