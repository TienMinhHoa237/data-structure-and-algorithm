import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([[1, 2], [1, 3], [2, 3]],), [2, 3], id="sample"),
        pytest.param(([[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]],), [1, 4], id="sample-with-tail"),
        pytest.param(([[1, 4], [1, 2], [2, 3], [3, 4], [4, 5]],), [3, 4], id="not-final-edge"),
        pytest.param(([[1, 3], [2, 3], [1, 2], [2, 4]],), [1, 2], id="order-determines-answer"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.findRedundantConnection(*args)
    assert actual == expected
