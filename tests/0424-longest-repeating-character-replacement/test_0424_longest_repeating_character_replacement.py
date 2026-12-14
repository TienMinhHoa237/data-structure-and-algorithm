import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('AABABBA', 1), 4, id="sample"),
        pytest.param(('ABAB', 2), 4, id="alternating"),
        pytest.param(('BAAAB', 0), 3, id="no-replacement"),
        pytest.param(('ABCD', 3), 4, id="whole-string"),
        pytest.param(('ABCCCC', 1), 5, id="best-at-end"),
        pytest.param(('Z', 0), 1, id="single"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.characterReplacement(*args)
    assert type(actual) is int and actual == expected


def test_seeded(solution):
    from collections import Counter
    from random import Random

    rng = Random(424)
    for _ in range(60):
        s = "".join(rng.choices("ABCD", k=rng.randrange(1, 18)))
        k = rng.randrange(len(s) + 1)
        expected = max(j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1)
                       if j - i - max(Counter(s[i:j]).values()) <= k)
        assert solution.characterReplacement(s, k) == expected, (s, k)
