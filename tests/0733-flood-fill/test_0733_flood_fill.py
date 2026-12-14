import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            ([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2),
            [[2, 2, 2], [2, 2, 0], [2, 0, 1]],
            id="sample",
        ),
        pytest.param(([[0, 0], [0, 0]], 0, 1, 0), [[0, 0], [0, 0]], id="same-color"),
        pytest.param(([[1, 0], [0, 1]], 0, 0, 3), [[3, 0], [0, 1]], id="diagonal-disconnected"),
        pytest.param(([[8]], 0, 0, 0), [[0]], id="single"),
        pytest.param(([[4, 4, 0, 4, 4]], 0, 1, 2), [[2, 2, 0, 4, 4]], id="thin-row-with-barrier"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.floodFill(*args)
    assert actual == expected
