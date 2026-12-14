import pytest


@pytest.mark.parametrize(
    "args, expected",
    [
        pytest.param(('A man, a plan, a canal: Panama',), True, id="sample"),
        pytest.param(('race a car',), False, id="not-palindrome"),
        pytest.param(('! .',), True, id="punctuation-only"),
        pytest.param(('0P',), False, id="digit-mismatch"),
        pytest.param(('1a_A1',), True, id="digit-match"),
        pytest.param(('x',), True, id="one-symbol"),
    ],
)
def test_examples_and_edges(solution, args, expected):
    actual = solution.isPalindrome(*args)
    assert actual is expected
