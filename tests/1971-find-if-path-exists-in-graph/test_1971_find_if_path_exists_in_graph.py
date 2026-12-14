import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((3, [[0, 1], [1, 2], [2, 0]], 0, 2), True, id="triangle"),
        pytest.param((6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5), False, id="disconnected"),
        pytest.param((1, [], 0, 0), True, id="same-vertex"),
        pytest.param((3, [], 0, 2), False, id="no-edges"),
        pytest.param((4, [[1, 0], [2, 1], [3, 2]], 0, 3), True, id="reverse-edge-direction"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.validPath(*args)
    assert actual is expected


def test_large_input(solution):
    assert solution.validPath(30_000, [[i, i + 1] for i in range(29_999)], 0, 29_999) is True
