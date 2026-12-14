import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('abcde', 'ace'), 3, id="sample"),
        pytest.param(('abc', 'abc'), 3, id="same"),
        pytest.param(('abc', 'def'), 0, id="disjoint"),
        pytest.param(('abc', 'cba'), 1, id="order-matters"),
        pytest.param(('aaa', 'aa'), 2, id="repetitions"),
        pytest.param(('bl', 'yby'), 1, id="not-substring"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.longestCommonSubsequence(*args)
    assert type(actual) is int and actual == expected


def test_large_input(solution):
    assert solution.longestCommonSubsequence("a" * 500, "b" * 500 + "a" * 500) == 500
