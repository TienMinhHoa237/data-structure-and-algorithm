import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(
            (['eat', 'tea', 'tan', 'ate', 'nat', 'bat'],),
            [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']],
            id="sample",
        ),
        pytest.param((['', 'a', '', 'b'],), [['', ''], ['a'], ['b']], id="empty-strings"),
        pytest.param(
            (['ab', 'ab', 'ba', 'aa', 'a'],),
            [['ab', 'ab', 'ba'], ['aa'], ['a']],
            id="multiplicity",
        ),
        pytest.param((['abc'],), [['abc']], id="single"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.groupAnagrams(*args)
    assert sorted(tuple(sorted(row)) for row in actual) == sorted(tuple(sorted(row)) for row in expected)
