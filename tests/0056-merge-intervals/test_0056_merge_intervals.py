import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            ([[1, 3], [2, 6], [8, 10], [15, 18]],),
            [[1, 6], [8, 10], [15, 18]],
            id="sample",
        ),
        pytest.param(([[1, 4], [4, 5]],), [[1, 5]], id="touching"),
        pytest.param(([[4, 5], [1, 9], [2, 3]],), [[1, 9]], id="unsorted-nested"),
        pytest.param(([[1, 1], [2, 2], [1, 1]],), [[1, 1], [2, 2]], id="point-intervals"),
        pytest.param(([[5, 7], [1, 3], [3, 5]],), [[1, 7]], id="transitive-overlap"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.merge(*args)
    assert sorted(map(tuple, actual)) == sorted(map(tuple, expected))
