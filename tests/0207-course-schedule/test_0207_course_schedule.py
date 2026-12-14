import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((2, [[1, 0]]), True, id="single-edge"),
        pytest.param((2, [[1, 0], [0, 1]]), False, id="cycle"),
        pytest.param(
            (5, [[1, 0], [3, 2], [2, 4], [4, 3]]),
            False,
            id="cycle-in-disconnected-component",
        ),
        pytest.param((4, [[1, 0], [2, 0], [3, 1], [3, 2]]), True, id="diamond"),
        pytest.param((6, []), True, id="no-dependencies"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.canFinish(*args)
    assert actual is expected
