import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[1, 3], [-2, 2]], 1), [[-2, 2]], id="sample"),
        pytest.param(([[3, 3], [5, -1], [-2, 4]], 2), [[3, 3], [-2, 4]], id="multiple"),
        pytest.param(([[0, 3], [2, 0], [0, 0]], 2), [[0, 0], [2, 0]], id="coordinate-order"),
        pytest.param(([[1, 1], [1, 1], [4, 4]], 2), [[1, 1], [1, 1]], id="duplicate-points-count"),
        pytest.param(([[1, 0], [0, 1]], 2), [[1, 0], [0, 1]], id="all-points"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.kClosest(*args)
    assert sorted(map(tuple, actual)) == sorted(map(tuple, expected))
