import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('abcabcbb',), 3, id="sample"),
        pytest.param(('',), 0, id="empty"),
        pytest.param(('bbbbb',), 1, id="all-equal"),
        pytest.param(('abba',), 2, id="left-pointer-regression"),
        pytest.param(('pwwkew',), 3, id="substring-not-subsequence"),
        pytest.param(('a !a',), 3, id="spaces-and-symbols"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.lengthOfLongestSubstring(*args)
    assert type(actual) is int and actual == expected


def test_seeded(solution):
    from random import Random

    rng = Random(3)
    for _ in range(70):
        s = "".join(rng.choices("abc !9", k=rng.randrange(18)))
        expected = max((j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                        if len(set(s[i:j])) == j - i), default=0)
        assert solution.lengthOfLongestSubstring(s) == expected, s
