import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('horse', 'ros'), 3, id="sample"),
        pytest.param(('intention', 'execution'), 5, id="mixed-operations"),
        pytest.param(('', 'abc'), 3, id="insert-from-empty"),
        pytest.param(('abcd', ''), 4, id="delete-to-empty"),
        pytest.param(('', ''), 0, id="both-empty"),
        pytest.param(('a', 'b'), 1, id="replace-instead-of-two-edits"),
        pytest.param(('repeat', 'repeat'), 0, id="identity"),
        pytest.param(('ab', 'ba'), 2, id="swap-cost"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.minDistance(*args)
    assert type(actual) is int and actual == expected
