import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            ([[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5],
              [5, 1, 1, 2, 4]],),
            [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]],
            id="sample",
        ),
        pytest.param(([[0]],), [[0, 0]], id="single"),
        pytest.param(([[2, 2], [2, 2]],), [[0, 0], [0, 1], [1, 0], [1, 1]], id="flat"),
        pytest.param(([[5, 2, 4, 3]],), [[0, 0], [0, 1], [0, 2], [0, 3]], id="one-row"),
        pytest.param(
            ([[1, 2, 3], [4, 5, 6], [7, 8, 9]],),
            [[0, 2], [1, 2], [2, 0], [2, 1], [2, 2]],
            id="increasing",
        ),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.pacificAtlantic(*args)
    assert sorted(map(tuple, actual)) == sorted(map(tuple, expected))
