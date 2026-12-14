import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[1, 3], [6, 9]], [2, 5]), [[1, 5], [6, 9]], id="sample"),
        pytest.param(
            ([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]),
            [[1, 2], [3, 10], [12, 16]],
            id="bridges-many",
        ),
        pytest.param(([], [5, 7]), [[5, 7]], id="empty"),
        pytest.param(([[5, 7]], [1, 2]), [[1, 2], [5, 7]], id="before"),
        pytest.param(([[1, 3]], [5, 5]), [[1, 3], [5, 5]], id="after"),
        pytest.param(([[1, 5]], [2, 3]), [[1, 5]], id="contained"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.insert(*args)
    assert actual == expected
