import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('23',), ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf'], id="sample"),
        pytest.param(('',), [], id="empty"),
        pytest.param(('7',), ['p', 'q', 'r', 's'], id="four-letters"),
        pytest.param(('9',), ['w', 'x', 'y', 'z'], id="mapping-9"),
        pytest.param(
            ('22',),
            ['aa', 'ab', 'ac', 'ba', 'bb', 'bc', 'ca', 'cb', 'cc'],
            id="repeated-digit",
        ),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.letterCombinations(*args)
    assert sorted(actual) == sorted(expected)
