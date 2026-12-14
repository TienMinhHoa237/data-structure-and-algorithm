import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((0,), False, id="zero"),
        pytest.param((1,), True, id="one"),
        pytest.param((16,), True, id="sample"),
        pytest.param((3,), False, id="not-power"),
        pytest.param((-8,), False, id="negative"),
        pytest.param((1073741824,), True, id="largest-power"),
        pytest.param((-2147483648,), False, id="lower-bound"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.isPowerOfTwo(*args)
    assert actual is expected
