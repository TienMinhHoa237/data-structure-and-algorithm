from random import Random
from string import ascii_lowercase

import pytest


@pytest.mark.parametrize(
    ("s", "t", "expected"),
    [
        pytest.param("anagram", "nagaram", True, id="sample-match"),
        pytest.param("rat", "car", False, id="sample-mismatch"),
        pytest.param("a", "a", True, id="single-match"),
        pytest.param("a", "b", False, id="single-mismatch"),
        pytest.param("aab", "abb", False, id="different-counts"),
        pytest.param("xy", "xyy", False, id="different-lengths"),
        pytest.param("aabbc", "cabba", True, id="repeated-letters"),
    ],
)
def test_examples_and_edges(solution, s, t, expected):
    assert solution.isAnagram(s, t) is expected


def test_seeded_against_sorted_characters(solution):
    rng = Random(2026)
    for _ in range(40):
        letters = rng.choices(ascii_lowercase, k=rng.randint(1, 30))
        s = "".join(letters)
        rng.shuffle(letters)
        assert solution.isAnagram(s, "".join(letters)) is True, s
        letters[0] = rng.choice(ascii_lowercase.replace(letters[0], ""))
        t = "".join(letters)
        assert solution.isAnagram(s, t) is (sorted(s) == sorted(t)), (s, t)


def test_maximum_length(solution):
    assert solution.isAnagram("a" * 49_999 + "z", "z" + "a" * 49_999) is True
