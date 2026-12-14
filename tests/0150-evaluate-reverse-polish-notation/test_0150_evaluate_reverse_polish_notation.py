import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((['2', '1', '+', '3', '*'],), 9, id="sample"),
        pytest.param((['4', '13', '5', '/', '+'],), 6, id="nested"),
        pytest.param((['7', '-3', '/'],), -2, id="negative-division"),
        pytest.param((['-1', '4', '/'],), 0, id="negative-truncates-to-zero"),
        pytest.param((['3', '8', '-'],), -5, id="operand-order"),
        pytest.param((['-11'],), -11, id="standalone"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.evalRPN(*args)
    assert type(actual) is int and actual == expected
