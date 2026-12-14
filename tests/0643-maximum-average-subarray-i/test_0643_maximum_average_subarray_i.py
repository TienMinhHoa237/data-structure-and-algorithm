import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(([1, 12, -5, -6, 50, 3], 4), 12.75, id="sample"),
        pytest.param(([-9, -2, -3, -7], 2), -2.5, id="negative-only"),
        pytest.param(([-3, 4, 2], 1), 4.0, id="unit-window"),
        pytest.param(([1, 2, 4], 3), 2.3333333333333335, id="entire-array"),
        pytest.param(([0, 0, 1, 4], 2), 2.5, id="best-last"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.findMaxAverage(*args)
    assert actual == pytest.approx(expected, rel=0, abs=1e-5)
