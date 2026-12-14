import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((2.0, 10), 1024.0, id="sample"),
        pytest.param((2.1, 3), 9.261, id="fractional-base"),
        pytest.param((2.0, -2), 0.25, id="negative-exponent"),
        pytest.param((-2.0, 3), -8.0, id="negative-odd"),
        pytest.param((-7.0, 0), 1.0, id="zero-power"),
        pytest.param((-1.0, -2147483648), 1.0, id="minimum-exponent"),
        pytest.param((0.0, 3), 0.0, id="zero-base"),
        pytest.param((1.000001, 10000), 1.0100501620330897, id="finite-near-one"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.myPow(*args)
    assert actual == pytest.approx(expected, rel=1e-6, abs=1e-6)
