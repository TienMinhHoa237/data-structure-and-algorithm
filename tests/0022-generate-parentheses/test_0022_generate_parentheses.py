import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param((1,), ['()'], id="one"),
        pytest.param((2,), ['(())', '()()'], id="two"),
        pytest.param((3,), ['((()))', '(()())', '(())()', '()(())', '()()()'], id="sample"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.generateParenthesis(*args)
    assert sorted(actual) == sorted(expected)


def test_complete_and_valid_at_limit(solution):
    from math import comb

    n = 8
    result = solution.generateParenthesis(n)
    assert len(result) == len(set(result)) == comb(2 * n, n) // (n + 1)
    for pattern in result:
        assert len(pattern) == 2 * n and set(pattern) == {"(", ")"}
        balance = 0
        for character in pattern:
            balance += 1 if character == "(" else -1
            assert balance >= 0, pattern
        assert balance == 0, pattern
