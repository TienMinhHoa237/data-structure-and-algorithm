import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('Hello World',), 5, id="sample"),
        pytest.param(('   fly me   to   the moon  ',), 4, id="trailing-spaces"),
        pytest.param(('luffy',), 5, id="one-word"),
        pytest.param(('  x   ',), 1, id="one-letter"),
        pytest.param(('abc     de',), 2, id="repeated-spaces"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.lengthOfLastWord(*args)
    assert type(actual) is int and actual == expected
