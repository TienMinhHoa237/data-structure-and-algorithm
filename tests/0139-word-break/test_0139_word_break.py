import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('leetcode', ['leet', 'code']), True, id="sample"),
        pytest.param(('applepenapple', ['apple', 'pen']), True, id="reuse"),
        pytest.param(('catsandog', ['cats', 'dog', 'sand', 'and', 'cat']), False, id="dead-end"),
        pytest.param(('cars', ['car', 'ca', 'rs']), True, id="greedy-longest-fails"),
        pytest.param(('abcd', ['abc', 'bcd']), False, id="prefix-only"),
        pytest.param(('a', ['a']), True, id="whole-string"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.wordBreak(*args)
    assert actual is expected


def test_large_input(solution):
    assert solution.wordBreak("a" * 299 + "b", ["a" * k for k in range(1, 21)]) is False
